"""Shared settlement scenarios for method-specific test classes."""

import csv
import json
import re
from html import escape
from pathlib import Path

from settle_expenses import net_balances, parse_csv, settle_expenses


_STANDARD_CSV = Path(__file__).with_name("data") / "standard_test_problems.csv"


def _read_standard_csv():
    cases = parse_csv(str(_STANDARD_CSV))
    solutions = {}
    comments = {}
    with _STANDARD_CSV.open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            case_id = row["case_id"].strip()
            comment = row.get("comment", "").strip()
            if comment:
                comments[case_id] = comment
            if row["solution"].strip():
                if case_id in solutions:
                    raise ValueError(f"Multiple saved solutions for case {case_id!r}")
                solutions[case_id] = json.loads(row["solution"])
    return cases, solutions, comments


def load_standard_csv_cases(test):
    """Load the expenses and saved minimum payment count for each case."""
    cases, solutions, _ = _read_standard_csv()
    test.assertTrue(cases)
    test.assertCountEqual(cases.keys(), solutions.keys())
    return cases, {case_id: len(payments) for case_id, payments in solutions.items()}


def _markdown_text(value):
    return escape(value, quote=False).replace("\\", "\\\\").replace("|", r"\|").replace("\n", "<br>")


def write_standard_test_markdown() -> Path:
    """Write an index and the standard cases with balances and saved solutions."""
    cases, solutions, comments = _read_standard_csv()
    index = ["# Standard test problems", "", "## Case index", ""]
    lines = []
    for position, (case_id, expenses) in enumerate(cases.items(), start=1):
        title = f"Case {_markdown_text(case_id)}"
        anchor = f"test-case-{position}"
        link_label = title.replace("[", r"\[").replace("]", r"\]")
        index_entry = f"- [{link_label}](#{anchor})"
        lines.extend([f'<a name="{anchor}"></a>', "", f"## {title}", ""])
        if case_id in comments:
            comment = comments[case_id]
            first_sentence = re.split(r"(?<=[.!?])\s+", comment, maxsplit=1)[0]
            index_entry += f" — {_markdown_text(first_sentence)}"
            lines.extend([_markdown_text(comment), ""])
        index.append(index_entry)
        lines.extend([
            "| Payer | Amount | Participants (in order) |",
            "| --- | ---: | --- |",
        ])
        for expense in expenses:
            payer = _markdown_text(expense["payer"])
            participants = _markdown_text(", ".join(expense["participants"]))
            lines.append(f"| {payer} | {expense['amount']} | {participants} |")

        lines.extend([
            "",
            "**Net balances**",
            "",
            "| Person | Net balance |",
            "| --- | ---: |",
        ])
        for person, balance in net_balances(expenses).items():
            amount = f"{balance:+d}" if balance else "0"
            lines.append(f"| {_markdown_text(person)} | {amount} |")
        lines.append("")

        if case_id not in solutions:
            lines.append("No exact solution recorded.")
        elif not solutions[case_id]:
            lines.append("**Exact solution** — no payments required.")
        else:
            payments = solutions[case_id]
            count = len(payments)
            noun = "payment" if count == 1 else "payments"
            lines.extend([
                f"**Exact solution ({count} {noun})**",
                "",
                "| Sender | Recipient | Amount |",
                "| --- | --- | ---: |",
            ])
            for payment in payments:
                sender = _markdown_text(payment["sender"])
                recipient = _markdown_text(payment["recipient"])
                lines.append(f"| {sender} | {recipient} | {payment['amount']} |")
        lines.append("")

    output = Path(__file__).parents[1] / "docs" / _STANDARD_CSV.with_suffix(".md").name
    output.write_text("\n".join([*index, "", *lines]), encoding="utf-8")
    return output


def check_settlement(test, expenses, payments):
    """Check that positive transfers settle the balances within the payment bound."""
    balances = net_balances(expenses)
    non_zero_count = sum(balance != 0 for balance in balances.values())
    test.assertLessEqual(len(payments), max(0, non_zero_count - 1))
    for payment in payments:
        sender = payment["sender"]
        recipient = payment["recipient"]
        amount = payment["amount"]
        test.assertNotEqual(sender, recipient)
        test.assertGreater(amount, 0)
        test.assertLessEqual(amount, -balances[sender])
        test.assertLessEqual(amount, balances[recipient])
        balances[sender] += amount
        balances[recipient] -= amount
    test.assertFalse(any(balances.values()))


def check_standard_csv_cases(test, method):
    """Compare cases solved exactly with the saved minimum payment counts."""
    cases, minimum_counts = load_standard_csv_cases(test)

    for case_id, expenses in cases.items():
        if method == "auto" and case_id == "nineteen_active_balances":
            # The separate auto routing test covers the greedy fallback.
            continue
        with test.subTest(case_id=case_id):
            if case_id == "nineteen_active_balances" and method in ("exact0", "exact1"):
                test.skipTest(f"The 19-balance case is too large for routine {method} tests")

            if method == "auto":
                payments = settle_expenses(expenses)
            else:
                payments = settle_expenses(expenses, method=method)
            test.assertEqual(len(payments), minimum_counts[case_id])
            check_settlement(test, expenses, payments)
