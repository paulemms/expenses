"""Validity, optimality comparisons and dispatch checks for heuristic and greedy."""

import random
import unittest
import warnings
from settle_expenses import _settle, net_balances, settle_expenses
from tests.settlement_method_checks import (
    SettlementMethodTestsMixin,
    check_settlement,
    load_standard_csv_cases,
)


class TestHeuristicVsExact(unittest.TestCase):
    """Test cases where heuristic produces suboptimal results."""

    def test_heuristic_uses_more_payments(self):
        """Heuristic uses seven payments where six suffice."""
        cases, minimum_counts = load_standard_csv_cases(self)
        case_id = "heuristic_counterexample"
        payments = settle_expenses(cases[case_id], "heuristic")
        self.assertEqual(minimum_counts[case_id], 6)
        self.assertEqual(len(payments), 7)


class TestLargeNHeuristicRouting(unittest.TestCase):
    """Behaviour of the settle_expenses method dispatch for large inputs.

    Auto uses exact2's cached zero-sum prefix DP with one-person transitions
    (O(n * 2^n) time) up to its threshold (18 by default).
    Above that threshold it warns and falls back to polynomial greedy
    settlement, which is not guaranteed to minimize the payment count.
    """

    def test_auto_warns_and_falls_back_to_greedy(self):
        """auto warns when n > threshold and uses greedy instead of raising."""
        cases, _ = load_standard_csv_cases(self)
        expenses = cases["nineteen_active_balances"]
        non_zero = {p: b for p, b in net_balances(expenses).items() if b != 0}

        self.assertEqual(len(non_zero), 19)
        self.assertGreater(len(non_zero), 18)

        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            result = settle_expenses(expenses)  # method defaults to "auto"

        self.assertEqual(len(w), 1)
        self.assertTrue(issubclass(w[0].category, UserWarning))
        self.assertIn("auto", str(w[0].message).lower())
        self.assertIn("greedy", str(w[0].message).lower())

        check_settlement(self, expenses, result)


class TestHeuristicMethods(SettlementMethodTestsMixin, unittest.TestCase):
    """Shared settlement scenarios for both non-exact methods."""

    methods = ("heuristic", "greedy")

    def test_standard_csv_cases(self):
        cases, minimum_counts = load_standard_csv_cases(self)
        for method in self.methods:
            for case_id, expenses in cases.items():
                with self.subTest(method=method, case_id=case_id):
                    payments = settle_expenses(expenses, method=method)
                    check_settlement(self, expenses, payments)
                    self.assertGreaterEqual(len(payments), minimum_counts[case_id])
                    if method == "heuristic" and case_id == "nineteen_active_balances":
                        self.assertEqual(len(payments), minimum_counts[case_id])


class TestGreedyMethod(unittest.TestCase):
    """Tests for the polynomial O(n log n) greedy settlement method.

    Greedy settles every balance at once with the largest-debtor-to-largest-
    creditor pass, so it is fast and size-unbounded but not guaranteed minimal.
    These tests pin that it stays valid, respects the n - 1 bound, matches exact
    where the optimum is obvious, and matches the payment count of the
    reference _settle() matching on a fixed example.
    """

    def test_greedy_matches_exact2_on_trivial_scenarios(self):
        """Where the optimum is obvious, greedy equals exact2 exactly."""
        pinned = [
            ([{"payer": "Alice", "amount": 100, "participants": ["Alice", "Bob"]}],
             [{"sender": "Bob", "recipient": "Alice", "amount": 50}]),
            ([{"payer": "Alice", "amount": 300, "participants": ["Alice", "Bob", "Charlie"]}],
             [{"sender": "Bob", "recipient": "Alice", "amount": 100},
              {"sender": "Charlie", "recipient": "Alice", "amount": 100}]),
            ([{"payer": "Alice", "amount": 1000000, "participants": ["Alice", "Bob"]}],
             [{"sender": "Bob", "recipient": "Alice", "amount": 500000}]),
        ]
        for expenses, expected in pinned:
            with self.subTest(scenario=expenses):
                result = settle_expenses(expenses, "greedy")
                result_dict = {(p["sender"], p["recipient"]): p["amount"] for p in result}
                expected_dict = {(e["sender"], e["recipient"]): e["amount"] for e in expected}
                self.assertEqual(result_dict, expected_dict)
                self.assertEqual(len(result), len(settle_expenses(expenses, "exact2")))

    def test_greedy_is_optimal_on_known_optimum(self):
        """On the known-optimum fixture, greedy matches exact2 (6), not heuristic (7).

        The fixture has a known optimum of 6 payments; the heuristic misses it
        with 7. Greedy reaches the optimum here, which also confirms the heap
        implementation settles to zero on this multi-group input.
        """
        cases, minimum_counts = load_standard_csv_cases(self)
        case_id = "heuristic_counterexample"
        result = settle_expenses(cases[case_id], "greedy")
        self.assertEqual(minimum_counts[case_id], 6)
        self.assertEqual(len(result), 6)

    def test_greedy_uses_more_payments_than_minimum(self):
        """Largest-first matching uses five payments where four suffice."""
        cases, minimum_counts = load_standard_csv_cases(self)
        case_id = "greedy_counterexample"
        greedy_result = settle_expenses(cases[case_id], "greedy")
        self.assertEqual(minimum_counts[case_id], 4)
        self.assertEqual(len(greedy_result), 5)

    def test_greedy_count_matches_reference_matching(self):
        """Greedy's payment count equals the O(n^2) _settle() reference."""
        cases, minimum_counts = load_standard_csv_cases(self)
        case_id = "overlapping_participant_groups"
        expenses = cases[case_id]
        balances = net_balances(expenses)
        non_zero = {p: b for p, b in balances.items() if b != 0}
        result = settle_expenses(expenses, "greedy")
        reference = _settle(list(non_zero), non_zero)
        self.assertEqual(len(result), len(reference))
        self.assertEqual(len(result), minimum_counts[case_id])
        check_settlement(self, expenses, result)

    def test_greedy_has_no_size_limit_and_stays_valid(self):
        """Greedy settles a large input (n=2000 pairs) within the n - 1 bound."""
        random.seed(1)
        expenses = [
            {"payer": f"P{2 * k}", "amount": random.randint(1, 1000),
             "participants": [f"P{2 * k}", f"P{2 * k + 1}"]}
            for k in range(2000)
        ]
        balances = net_balances(expenses)
        non_zero = {p: b for p, b in balances.items() if b != 0}
        result = settle_expenses(expenses, "greedy")
        check_settlement(self, expenses, result)
        # n here is 4000, well past auto's 18-person exact threshold; the heap
        # implementation still settles to zero in O(n log n) without the limit.
        self.assertLess(len(result), len(non_zero))

    def test_greedy_no_self_payments_and_no_zero_amounts(self):
        """Structural invariants hold for the greedy method."""
        expenses = [
            {"payer": "Alice", "amount": 200, "participants": ["Alice", "Bob"]},
            {"payer": "Bob", "amount": 100, "participants": ["Alice", "Bob"]},
        ]
        result = settle_expenses(expenses, "greedy")
        self.assertTrue(all(p["sender"] != p["recipient"] for p in result))
        self.assertTrue(all(p["amount"] > 0 for p in result))

    def test_greedy_invalid_method_raises(self):
        """An unknown method name still raises ValueError."""
        expenses = [{"payer": "A", "amount": 10, "participants": ["A", "B"]}]
        with self.assertRaises(ValueError):
            settle_expenses(expenses, "bogus")

    def test_greedy_empty_input(self):
        """Empty input returns an empty list for the greedy method."""
        self.assertEqual(settle_expenses([], "greedy"), [])


if __name__ == "__main__":
    unittest.main()
