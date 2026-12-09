"""Shared settlement scenarios for method-specific test classes."""

import csv
import json
from pathlib import Path

from settle_expenses import net_balances, parse_csv, settle_expenses

def load_standard_csv_cases(test):
    """Load the expenses and saved minimum payment count for each case."""
    csv_path = Path(__file__).with_name("data") / "standard_test_problems.csv"
    cases = parse_csv(str(csv_path))
    minimum_counts = {}
    with csv_path.open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            if row["solution"]:
                case_id = row["case_id"]
                test.assertNotIn(case_id, minimum_counts)
                minimum_counts[case_id] = len(json.loads(row["solution"]))
    test.assertTrue(cases)
    test.assertCountEqual(cases.keys(), minimum_counts.keys())
    return cases, minimum_counts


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
