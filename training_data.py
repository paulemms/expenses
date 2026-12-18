"""Create exact2-labelled expense problems for supervised learning.

Each legal first payment transfers the smaller of the debt and credit.
Its loss is 0 if an optimal settlement can start with it and 1 otherwise.
Run python training_data.py --help for the CSV commands.
"""

import csv
import sys
from itertools import chain
from typing import Iterable, Iterator, List, Tuple, TypedDict

from settle_expenses import (
    Balances, Expense, Payment, _exact2_tables, net_balances, parse_csv,
    validate_expense,
)


class LabelledPayment(Payment):
    """A legal first payment and the exact cost of choosing it."""

    remaining_minimum: int
    loss: int


class TrainingProblem(TypedDict):
    """One expense ledger, its non-zero balances and all first-move labels."""

    case_id: str
    expenses: List[Expense]
    balances: Balances
    minimum_payments: int
    actions: List[LabelledPayment]


def label_problem(expenses: List[Expense], case_id: str = "1") -> TrainingProblem:
    """Label every debtor-creditor pair using a single exact2 table.

    Keep ties across all maximum partitions. Already settled ledgers have
    minimum zero and no actions. Time is O(n * 2**n) for n active people.
    """
    if not isinstance(case_id, str) or not case_id.strip():
        raise ValueError("case_id must be a non-empty string")
    for row, expense in enumerate(expenses, 1):
        validate_expense(expense, row)
    balances = {p: b for p, b in net_balances(expenses).items() if b}
    people = sorted(balances)
    tables = _exact2_tables(people, balances)
    full = (1 << len(people)) - 1
    groups = tables.counts[full]
    minimum = len(people) - groups

    # A group G can occur in a maximum partition iff it sums to zero and
    # F(S \ G) + 1 = F(S). Collect all possible partners for each debtor.
    debtors = [i for i, p in enumerate(people) if balances[p] < 0]
    creditors = [i for i, p in enumerate(people) if balances[p] > 0]
    debtor_mask = sum(1 << i for i in debtors)
    partners = [0] * len(people)
    for group in range(1, full + 1):
        if tables.sums[group] or tables.counts[full ^ group] + 1 != groups:
            continue
        members = group & debtor_mask
        while members:
            bit = members & -members
            partners[bit.bit_length() - 1] |= group
            members ^= bit

    actions: List[LabelledPayment] = []
    for i in debtors:
        for j in creditors:
            sender, recipient = people[i], people[j]
            loss = 0 if partners[i] & (1 << j) else 1
            actions.append({
                "sender": sender,
                "recipient": recipient,
                "amount": min(-balances[sender], balances[recipient]),
                "remaining_minimum": minimum - 1 + loss,
                "loss": loss,
            })
    return {
        "case_id": case_id.strip(),
        "expenses": expenses,
        "balances": balances,
        "minimum_payments": minimum,
        "actions": actions,
    }


def load_training_set(csv_path: str) -> Iterator[TrainingProblem]:
    """Label the cases in a project CSV, ignoring any saved answers."""
    for case_id, expenses in parse_csv(csv_path).items():
        yield label_problem(expenses, case_id)


class _Sampler:
    """Local, reproducible Park-Miller sequence for synthetic bills."""

    def __init__(self, seed: int) -> None:
        self.state = seed % 2147483646 + 1

    def below(self, limit: int) -> int:
        self.state = self.state * 48271 % 2147483647
        return self.state * limit // 2147483647

    def shuffle(self, people: List[str]) -> None:
        for i in range(len(people) - 1, 0, -1):
            j = self.below(i + 1)
            people[i], people[j] = people[j], people[i]


def _group_expenses(people: List[str], max_amount: int, rng: _Sampler) -> List[Expense]:
    """Draw shared bills within a group, keeping every member active."""
    expenses: List[Expense] = []
    for _ in range(len(people)):
        rng.shuffle(people)
        payer = people[0]
        participants = people[1:2 + rng.below(len(people) - 1)]
        if rng.below(2):
            participants.insert(rng.below(len(participants) + 1), payer)
        expenses.append({"payer": payer, "amount": 1 + rng.below(max_amount),
                         "participants": participants})

    # A person may have missed every bill or broken even. Let an existing
    # creditor cover a bill for them. If all balances vanished, pick a payer.
    balances = net_balances(expenses)
    payer = next((p for p in people if balances.get(p, 0) > 0), people[0])
    for person in people:
        if person != payer and not balances.get(person):
            expenses.append({"payer": payer, "amount": 1 + rng.below(max_amount),
                             "participants": [person]})
    return expenses


def generate_training_set(
    count: int, *, min_people: int = 4, max_people: int = 10,
    max_amount: int = 100, seed: int = 42,
) -> Iterator[TrainingProblem]:
    """Yield count labelled problems with min_people to max_people active people.

    Mix whole-ledger bills with bills drawn within independent groups.
    Only exact2 determines the minimum and labels. Set both size limits
    equal for fixed-size inputs. Amounts range from 1 to max_amount.
    """
    for name, value in (
        ("count", count), ("min_people", min_people), ("max_people", max_people),
        ("max_amount", max_amount), ("seed", seed),
    ):
        if type(value) is not int:
            raise ValueError(f"{name} must be an integer")
    if count < 1 or max_amount < 1:
        raise ValueError("count and max_amount must be positive")
    if not 2 <= min_people <= max_people:
        raise ValueError("Expected 2 <= min_people <= max_people")

    rng = _Sampler(seed)
    for case in range(1, count + 1):
        n = min_people + rng.below(max_people - min_people + 1)
        people = [f"P{i}" for i in range(1, n + 1)]
        rng.shuffle(people)
        # Reserve two people per group. Independent groups make costly
        # actions common even when amounts are large.
        groups = 1
        if n >= 4 and rng.below(2):
            groups = 2 + rng.below(n // 2 - 1)
        expenses: List[Expense] = []
        for left in range(groups - 1, 0, -1):
            max_size = len(people) - 2 * left
            size = 2 + rng.below(max_size - 1)
            expenses.extend(_group_expenses(people[:size], max_amount, rng))
            people = people[size:]
        expenses.extend(_group_expenses(people, max_amount, rng))
        yield label_problem(expenses, str(case))


def _csv_problems(problems: Iterable[TrainingProblem]) -> Iterator[TrainingProblem]:
    """Keep separate cases from merging when the CSV is read back."""
    seen = set()
    for problem in problems:
        case = problem["case_id"]
        if case in seen:
            raise ValueError(f"Duplicate case_id {case!r} in training set")
        if not problem["expenses"]:
            raise ValueError(f"Case {case!r} has no expense rows to write")
        seen.add(case)
        yield problem


def write_training_set(prefix: str, problems: Iterable[TrainingProblem]) -> Tuple[int, int]:
    """Create two new CSV files and return the numbers of problems and actions.

    PREFIX_expenses.csv can be read by parse_csv. PREFIX_actions.csv
    contains one row per legal first move, including the other balances
    in ascending order as a semicolon-separated field.
    """
    expense_path = f"{prefix}_expenses.csv"
    action_path = f"{prefix}_actions.csv"
    # Check both destinations before creating either. Exclusive creation
    # also protects files created between this check and opening the files.
    for path in (expense_path, action_path):
        try:
            with open(path, "rb"):
                raise FileExistsError(f"Output file already exists: {path}")
        except FileNotFoundError:
            pass

    # Validate generator arguments or parse the input before writing headers.
    cases = _csv_problems(problems)
    first = next(cases, None)
    if first is None:
        raise ValueError("No expense problems to write")
    case_count = action_count = 0
    with open(expense_path, "x", newline="", encoding="utf-8") as bills, \
            open(action_path, "x", newline="", encoding="utf-8") as labels:
        expenses = csv.writer(bills)
        actions = csv.writer(labels)
        expenses.writerow(["case_id", "payer", "amount", "participants", "minimum_payments"])
        actions.writerow([
            "case_id", "sender", "recipient", "amount", "sender_balance",
            "recipient_balance", "other_balances", "minimum_payments", "remaining_minimum", "loss",
        ])
        for problem in chain((first,), cases):
            case_count += 1
            case = problem["case_id"]
            minimum = problem["minimum_payments"]
            for bill in problem["expenses"]:
                expenses.writerow([case, bill["payer"], bill["amount"],
                                   ";".join(bill["participants"]), minimum])
            balances = problem["balances"]
            for action in problem["actions"]:
                sender, recipient = action["sender"], action["recipient"]
                others = sorted(b for p, b in balances.items() if p not in (sender, recipient))
                actions.writerow([
                    case, sender, recipient, action["amount"], balances[sender],
                    balances[recipient], ";".join(map(str, others)), minimum,
                    action["remaining_minimum"], action["loss"],
                ])
                action_count += 1
    return case_count, action_count


_USAGE = """Usage:
  python training_data.py generate PREFIX COUNT [SEED [PEOPLE]]
  python training_data.py label INPUT.csv PREFIX

Creates PREFIX_expenses.csv and PREFIX_actions.csv using exact2.
By default there are 4 to 10 active people and the seed is 42.
Supply PEOPLE for a fixed number of active people per problem."""


def main(args: List[str]) -> int:
    """Generate or label cases from command-line arguments."""
    if args in (["-h"], ["--help"]):
        print(_USAGE)
        return 0
    try:
        if len(args) in (3, 4, 5) and args[0] == "generate":
            prefix = args[1]
            seed = int(args[3]) if len(args) >= 4 else 42
            if len(args) == 5:
                n = int(args[4])
                problems = generate_training_set(int(args[2]), min_people=n, max_people=n, seed=seed)
            else:
                problems = generate_training_set(int(args[2]), seed=seed)
        elif len(args) == 3 and args[0] == "label":
            prefix = args[2]
            problems = load_training_set(args[1])
        else:
            print(_USAGE, file=sys.stderr)
            return 2
        cases, actions = write_training_set(prefix, problems)
    except (ValueError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    print(f"{cases} problems in {prefix}_expenses.csv")
    print(f"{actions} labelled payments in {prefix}_actions.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
