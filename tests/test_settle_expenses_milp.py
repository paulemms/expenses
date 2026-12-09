"""Checks for the optional SciPy settlement solver."""

import random
import unittest

from settle_expenses import net_balances, settle_expenses
from tests.settlement_method_checks import load_standard_csv_cases

try:
    from scipy import optimize
except ModuleNotFoundError as exc:
    if exc.name != "scipy":
        raise
    optimize = None

if hasattr(optimize, "milp"):
    from settle_expenses_milp import settle_expenses_milp


@unittest.skipUnless(hasattr(optimize, "milp"), "SciPy 1.9 or later is required")
class TestSettleExpensesMilp(unittest.TestCase):
    def test_empty_and_zero_balances(self):
        self.assertEqual(settle_expenses_milp([]), [])
        expenses = [{"payer": "A", "amount": 5, "participants": ["A"]}]
        self.assertEqual(settle_expenses_milp(expenses), [])

    def test_rejects_balances_outside_double_precision_integer_range(self):
        expenses = [{"payer": "A", "amount": 2**53 + 1, "participants": ["B"]}]
        with self.assertRaisesRegex(ValueError, "exact integer range"):
            settle_expenses_milp(expenses)

    def test_standard_csv_cases(self):
        cases, minimum_counts = load_standard_csv_cases(self)
        for case_id, expenses in cases.items():
            with self.subTest(case_id=case_id):
                payments = settle_expenses_milp(expenses)
                self.assertEqual(len(payments), minimum_counts[case_id])
                self.assert_settles(expenses, payments)

    def test_matches_exact2_on_random_cases(self):
        rng = random.Random(42)
        for case in range(30):
            people = [str(index) for index in range(rng.randint(2, 8))]
            expenses = [
                {
                    "payer": rng.choice(people),
                    "amount": rng.randint(0, 50),
                    "participants": rng.sample(people, rng.randint(1, len(people))),
                }
                for _ in range(rng.randint(1, 10))
            ]
            with self.subTest(case=case):
                payments = settle_expenses_milp(expenses)
                self.assertEqual(len(payments), len(settle_expenses(expenses, "exact2")))
                self.assert_settles(expenses, payments)

    def assert_settles(self, expenses, payments):
        balances = net_balances(expenses)
        remaining = balances.copy()
        for payment in payments:
            sender, recipient, amount = payment["sender"], payment["recipient"], payment["amount"]
            self.assertIs(type(amount), int)
            self.assertGreater(amount, 0)
            self.assertLess(balances[sender], 0)
            self.assertGreater(balances[recipient], 0)
            remaining[sender] += amount
            remaining[recipient] -= amount
        self.assertFalse(any(remaining.values()))


if __name__ == "__main__":
    unittest.main()
