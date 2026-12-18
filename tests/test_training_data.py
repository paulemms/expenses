"""Check the training targets independently of exact2's subset labelling rule."""

import csv
import unittest
from unittest.mock import mock_open, patch

from settle_expenses import _exact2_tables, net_balances, parse_csv, settle_expenses
from tests.settlement_method_checks import load_standard_csv_cases
from training_data import generate_training_set, label_problem, load_training_set, write_training_set


class TestTrainingLabels(unittest.TestCase):
    def test_each_action_against_independent_exact1(self):
        for problem in generate_training_set(30, min_people=2, max_people=8, seed=17):
            with self.subTest(case=problem["case_id"]):
                expenses = problem["expenses"]
                minimum = len(settle_expenses(expenses, method="exact1"))
                self.assertEqual(problem["minimum_payments"], minimum)
                b = problem["balances"]
                pairs = [(i, j) for i in b for j in b if b[i] < 0 < b[j]]
                self.assertCountEqual(
                    [(a["sender"], a["recipient"]) for a in problem["actions"]], pairs
                )
                for action in problem["actions"]:
                    sender, recipient = action["sender"], action["recipient"]
                    amount = min(-b[sender], b[recipient])
                    self.assertEqual(action["amount"], amount)
                    # Recording the payment as a new expense leaves exactly
                    # the balances after that first action.
                    paid = {"payer": sender, "participants": [recipient], "amount": amount}
                    remaining = len(settle_expenses(expenses + [paid], method="exact1"))
                    self.assertEqual(action["remaining_minimum"], remaining)
                    self.assertEqual(action["loss"], 1 + remaining - minimum)
                    self.assertIn(action["loss"], (0, 1))

    def test_six_friends_use_one_table(self):
        cases, _ = load_standard_csv_cases(self)
        with patch("training_data._exact2_tables", wraps=_exact2_tables) as solve:
            problem = label_problem(cases["greedy_counterexample"])
        solve.assert_called_once()
        self.assertEqual(problem["minimum_payments"], 4)
        labels = {(a["sender"], a["recipient"]): a["loss"] for a in problem["actions"]}
        self.assertEqual([[labels[i, j] for j in "ABC"] for i in "DEF"],
                         [[1, 0, 0], [0, 1, 1], [1, 0, 0]])

    def test_alternative_maximum_partitions_are_all_labelled(self):
        problem = label_problem([
            {"payer": "A", "amount": 5, "participants": ["C"]},
            {"payer": "B", "amount": 5, "participants": ["D"]},
        ])
        self.assertEqual(problem["minimum_payments"], 2)
        self.assertEqual([a["loss"] for a in problem["actions"]], [0, 0, 0, 0])

    def test_standard_cases_including_19_balances(self):
        cases, minima = load_standard_csv_cases(self)
        for case_id, expenses in cases.items():
            with self.subTest(case=case_id):
                problem = label_problem(expenses, case_id)
                self.assertEqual(problem["minimum_payments"], minima[case_id])
                self.assertEqual(problem["balances"],
                                 {p: b for p, b in net_balances(expenses).items() if b})
                self.assertEqual(any(a["loss"] == 0 for a in problem["actions"]),
                                 bool(minima[case_id]))
                for action in problem["actions"]:
                    paid = {"payer": action["sender"], "amount": action["amount"],
                            "participants": [action["recipient"]]}
                    residual = expenses + [paid]
                    if case_id == "nineteen_active_balances":
                        # All debts are one unit. Greedy meets the debtor-count
                        # lower bound here, so no large exact1 search is needed.
                        remaining = len(settle_expenses(residual, method="greedy"))
                        debts = sum(b < 0 for b in net_balances(residual).values())
                        self.assertEqual(remaining, debts)
                    else:
                        remaining = len(settle_expenses(residual, method="exact1"))
                    self.assertEqual(action["loss"], 1 + remaining - minima[case_id])

    def test_settled_and_invalid_inputs(self):
        for expenses in ([], [{"payer": "A", "amount": 5, "participants": ["A"]}]):
            problem = label_problem(expenses)
            self.assertEqual(problem["minimum_payments"], 0)
            self.assertEqual(problem["actions"], [])
            self.assertEqual(problem["balances"], {})
        with self.assertRaisesRegex(ValueError, "Row 1"):
            label_problem([{"payer": "A", "participants": ["A"], "amount": True}])
        with self.assertRaisesRegex(ValueError, "case_id"):
            label_problem([], case_id=" ")


class TestTrainingSets(unittest.TestCase):
    def test_reproducible_problems_with_both_labels(self):
        problems = list(generate_training_set(20, seed=23))
        self.assertEqual(problems, list(generate_training_set(20, seed=23)))
        self.assertNotEqual(problems, list(generate_training_set(20, seed=24)))
        self.assertEqual([p["case_id"] for p in problems], [str(i) for i in range(1, 21)])
        self.assertEqual({a["loss"] for p in problems for a in p["actions"]}, {0, 1})

    def test_people_and_bill_limits_including_unit_amounts(self):
        for n in range(2, 9):
            for problem in generate_training_set(10, min_people=n, max_people=n, max_amount=1):
                self.assertEqual(len(problem["balances"]), n)
                self.assertEqual(sum(problem["balances"].values()), 0)
                self.assertTrue(all(e["amount"] == 1 for e in problem["expenses"]))

    def test_invalid_settings(self):
        for kwargs in ({"count": 0}, {"count": 1, "min_people": 1},
                       {"count": 1, "min_people": 6, "max_people": 5},
                       {"count": 1, "max_amount": 0}, {"count": 1, "seed": True}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                list(generate_training_set(**kwargs))

    def test_csv_round_trip_and_action_features(self):
        expenses = [{"payer": "A, B", "amount": 7, "participants": ["C", "D", "É"]}]
        problem = label_problem(expenses, "custom")
        bills, labels = mock_open()(), mock_open()()
        with patch("builtins.open", side_effect=[FileNotFoundError, FileNotFoundError,
                                                bills, labels]):
            self.assertEqual(write_training_set("demo", iter([problem])), (1, 3))

        raw = "".join(call.args[0] for call in bills.write.call_args_list)
        with patch("builtins.open", mock_open(read_data=raw)):
            self.assertEqual(parse_csv("demo_expenses.csv"), {"custom": expenses})
            self.assertEqual(list(load_training_set("demo_expenses.csv")), [problem])

        rows = list(csv.DictReader(call.args[0] for call in labels.write.call_args_list))
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0], {
            "case_id": "custom", "sender": "C", "recipient": "A, B", "amount": "3",
            "sender_balance": "-3", "recipient_balance": "7", "other_balances": "-2;-2",
            "minimum_payments": "3", "remaining_minimum": "2", "loss": "0",
        })

    def test_existing_output_is_protected(self):
        with patch("builtins.open", side_effect=[FileNotFoundError, mock_open()()]) as opened:
            with self.assertRaisesRegex(FileExistsError, "demo_actions.csv"):
                write_training_set("demo", generate_training_set(1))
        self.assertTrue(all(call.args[1] == "rb" for call in opened.call_args_list))

    def test_empty_input_creates_no_files(self):
        for problems in ([], [label_problem([])], generate_training_set(0)):
            with patch("builtins.open", side_effect=FileNotFoundError) as opened:
                with self.assertRaises(ValueError):
                    write_training_set("demo", problems)
            self.assertTrue(all(call.args[1] == "rb" for call in opened.call_args_list))

    def test_duplicate_case_ids_cannot_silently_merge(self):
        problem = next(generate_training_set(1))
        with patch("builtins.open", side_effect=[FileNotFoundError, FileNotFoundError,
                                                mock_open()(), mock_open()()]):
            with self.assertRaisesRegex(ValueError, "Duplicate case_id"):
                write_training_set("demo", [problem, problem])


if __name__ == "__main__":
    unittest.main()
