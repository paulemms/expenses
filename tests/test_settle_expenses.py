"""
Unit tests for settle_expenses.py
"""

import unittest
from settle_expenses import (
    settle_expenses,
    validate_expense,
    parse_csv,
    net_balances,
)
import tempfile
import os

from tests.settlement_method_checks import check_standard_csv_cases


class TestAutoSettlement(unittest.TestCase):
    """Tests for the settle_expenses function (default 'auto' method)."""

    def test_empty_input(self):
        """Empty input should return empty list."""
        result = settle_expenses([])
        self.assertEqual(result, [])

    def test_standard_csv_cases(self):
        check_standard_csv_cases(self, method="auto")

    def test_two_people_even_split(self):
        """Two people, equal split."""
        expenses = [{"payer": "Alice", "amount": 100, "participants": ["Alice", "Bob"]}]
        result = settle_expenses(expenses)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["sender"], "Bob")
        self.assertEqual(result[0]["recipient"], "Alice")
        self.assertEqual(result[0]["amount"], 50)

    def test_three_people_even_split(self):
        """Three people, equal split."""
        expenses = [{"payer": "Alice", "amount": 300, "participants": ["Alice", "Bob", "Charlie"]}]
        result = settle_expenses(expenses)
        self.assertEqual(len(result), 2)
        amounts_from = {p["sender"]: p["amount"] for p in result}
        self.assertEqual(amounts_from.get("Bob"), 100)
        self.assertEqual(amounts_from.get("Charlie"), 100)

    def test_uneven_split(self):
        """Uneven split: 100 among 3 people."""
        expenses = [{"payer": "Alice", "amount": 100, "participants": ["Alice", "Bob", "Charlie"]}]
        result = settle_expenses(expenses)
        self.assertTrue(all(p["amount"] > 0 for p in result))
        total_paid = sum(p["amount"] for p in result)
        self.assertEqual(total_paid, 66)

    def test_payer_not_in_participants(self):
        """Payer who is not a participant."""
        expenses = [
            {"payer": "Dave", "amount": 100, "participants": ["Alice", "Bob"]}
        ]
        result = settle_expenses(expenses)
        self.assertTrue(len(result) >= 1)
        total_received = sum(p["amount"] for p in result if p["recipient"] == "Dave")
        self.assertEqual(total_received, 100)

    def test_large_amount(self):
        """Large integer amount."""
        expenses = [{"payer": "Alice", "amount": 1000000, "participants": ["Alice", "Bob"]}]
        result = settle_expenses(expenses)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["amount"], 500000)

    def test_multiple_independent_cases(self):
        """Multiple independent cases in one CSV processed correctly."""
        csv_content = """case_id,payer,amount,participants
1,Alice,100,Alice;Bob
2,Charlie,200,Charlie;Dave
"""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f:
            f.write(csv_content)
            tmp_path = f.name

        try:
            expenses_by_case = parse_csv(tmp_path)
            self.assertIn("1", expenses_by_case)
            self.assertIn("2", expenses_by_case)
            self.assertEqual(len(expenses_by_case["1"]), 1)
            self.assertEqual(len(expenses_by_case["2"]), 1)

            result_1 = settle_expenses(expenses_by_case["1"])
            result_2 = settle_expenses(expenses_by_case["2"])
            self.assertEqual(len(result_1), 1)
            self.assertEqual(len(result_2), 1)
        finally:
            os.unlink(tmp_path)


class TestValidateExpense(unittest.TestCase):
    """Tests for validate_expense function."""

    def test_valid_expense(self):
        """Valid expense should pass validation."""
        expense = {"payer": "Alice", "amount": 100, "participants": ["Alice", "Bob"]}
        validate_expense(expense, 1)

    def test_missing_payer(self):
        """Missing payer should raise ValueError."""
        expense = {"amount": 100, "participants": ["Alice", "Bob"]}
        with self.assertRaises(ValueError):
            validate_expense(expense, 1)

    def test_negative_amount(self):
        """Negative amount should raise ValueError."""
        expense = {"payer": "Alice", "amount": -100, "participants": ["Alice", "Bob"]}
        with self.assertRaises(ValueError):
            validate_expense(expense, 1)

    def test_non_integer_amount(self):
        """Non-integer amount should raise ValueError."""
        expense = {"payer": "Alice", "amount": 100.5, "participants": ["Alice", "Bob"]}
        with self.assertRaises(ValueError):
            validate_expense(expense, 1)

    def test_boolean_amount(self):
        """Boolean amount should raise ValueError."""
        expense = {"payer": "Alice", "amount": True, "participants": ["Alice", "Bob"]}
        with self.assertRaises(ValueError):
            validate_expense(expense, 1)

    def test_empty_participants(self):
        """Empty participant list should raise ValueError."""
        expense = {"payer": "Alice", "amount": 100, "participants": []}
        with self.assertRaises(ValueError):
            validate_expense(expense, 1)

    def test_duplicate_participants(self):
        """Duplicate participants should raise ValueError."""
        expense = {"payer": "Alice", "amount": 100, "participants": ["Alice", "Alice"]}
        with self.assertRaises(ValueError):
            validate_expense(expense, 1)

    def test_empty_payer_name(self):
        """Empty payer name should raise ValueError."""
        expense = {"payer": "", "amount": 100, "participants": ["Alice", "Bob"]}
        with self.assertRaises(ValueError):
            validate_expense(expense, 1)

    def test_whitespace_trimming(self):
        """Whitespace in payer should be trimmed."""
        expense = {"payer": "  Alice  ", "amount": 100, "participants": [" Alice ", " Bob "]}
        validate_expense(expense, 1)


class TestParseCsv(unittest.TestCase):
    """Tests for parse_csv function."""

    def test_parse_valid_csv(self):
        """Valid CSV should parse correctly."""
        csv_content = """case_id,payer,amount,participants
1,Alice,100,Alice;Bob
2,Bob,200,Bob;Charlie
"""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f:
            f.write(csv_content)
            tmp_path = f.name

        try:
            result = parse_csv(tmp_path)
            self.assertEqual(len(result), 2)
            self.assertIn("1", result)
            self.assertIn("2", result)
            self.assertEqual(result["1"][0]["amount"], 100)
            self.assertEqual(result["2"][0]["payer"], "Bob")
        finally:
            os.unlink(tmp_path)

    def test_missing_columns(self):
        """CSV with missing columns should raise ValueError."""
        csv_content = """case_id,payer,amount
1,Alice,100
"""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f:
            f.write(csv_content)
            tmp_path = f.name

        try:
            with self.assertRaises(ValueError):
                parse_csv(tmp_path)
        finally:
            os.unlink(tmp_path)

    def test_empty_file(self):
        """Empty CSV should raise ValueError."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f:
            f.write("")
            tmp_path = f.name

        try:
            with self.assertRaises(ValueError):
                parse_csv(tmp_path)
        finally:
            os.unlink(tmp_path)

    def test_file_not_found(self):
        """Non-existent file should raise FileNotFoundError."""
        with self.assertRaises(FileNotFoundError):
            parse_csv("/nonexistent/file.csv")

    def test_semicolon_splitting(self):
        """Participants should be split on semicolons."""
        csv_content = """case_id,payer,amount,participants
1,Alice,100,Alice; Bob ; Charlie
"""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f:
            f.write(csv_content)
            tmp_path = f.name

        try:
            result = parse_csv(tmp_path)
            participants = result["1"][0]["participants"]
            self.assertEqual(participants, ["Alice", "Bob", "Charlie"])
        finally:
            os.unlink(tmp_path)

    def test_unicode_in_csv(self):
        """Unicode in CSV should parse correctly."""
        csv_content = "1,Älice,100,Älice; Böb"
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f:
            f.write("case_id,payer,amount,participants\n")
            f.write(csv_content + "\n")
            tmp_path = f.name

        try:
            result = parse_csv(tmp_path)
            self.assertEqual(result["1"][0]["payer"], "Älice")
        finally:
            os.unlink(tmp_path)

    def test_malformed_row(self):
        """Malformed row should raise ValueError with row number."""
        csv_content = """case_id,payer,amount,participants
1,Alice,-100,Alice;Bob
"""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f:
            f.write(csv_content)
            tmp_path = f.name

        try:
            with self.assertRaises(ValueError) as cm:
                parse_csv(tmp_path)
            self.assertIn("Row 2", str(cm.exception))
        finally:
            os.unlink(tmp_path)


class TestNetBalances(unittest.TestCase):
    """Tests for the net_balances function."""

    def test_single_expense_two_people(self):
        """Single expense between two people."""
        expenses = [{"payer": "Alice", "amount": 100, "participants": ["Alice", "Bob"]}]
        balances = net_balances(expenses)
        self.assertEqual(balances["Alice"], 50)
        self.assertEqual(balances["Bob"], -50)

    def test_single_expense_three_people(self):
        """Single expense split among three people."""
        expenses = [{"payer": "Alice", "amount": 300, "participants": ["Alice", "Bob", "Charlie"]}]
        balances = net_balances(expenses)
        self.assertEqual(balances["Alice"], 200)
        self.assertEqual(balances["Bob"], -100)
        self.assertEqual(balances["Charlie"], -100)

    def test_uneven_split(self):
        """Uneven split distributes remainder to first participants."""
        expenses = [{"payer": "Alice", "amount": 100, "participants": ["Alice", "Bob", "Charlie"]}]
        balances = net_balances(expenses)
        self.assertEqual(balances["Alice"], 66)
        self.assertEqual(balances["Bob"], -33)
        self.assertEqual(balances["Charlie"], -33)

    def test_multiple_expenses(self):
        """Multiple expenses accumulate correctly."""
        expenses = [
            {"payer": "Alice", "amount": 100, "participants": ["Alice", "Bob"]},
            {"payer": "Bob", "amount": 100, "participants": ["Alice", "Bob"]},
        ]
        balances = net_balances(expenses)
        self.assertEqual(balances["Alice"], 0)
        self.assertEqual(balances["Bob"], 0)

    def test_payer_not_in_participants(self):
        """Payer not in participants list."""
        expenses = [{"payer": "Dave", "amount": 100, "participants": ["Alice", "Bob"]}]
        balances = net_balances(expenses)
        self.assertEqual(balances["Dave"], 100)
        self.assertEqual(balances["Alice"], -50)
        self.assertEqual(balances["Bob"], -50)

    def test_zero_sum(self):
        """Net balances should sum to zero."""
        expenses = [
            {"payer": "Alice", "amount": 100, "participants": ["Alice", "Bob", "Charlie"]},
            {"payer": "Bob", "amount": 200, "participants": ["Bob", "Charlie", "Dave"]},
        ]
        balances = net_balances(expenses)
        self.assertEqual(sum(balances.values()), 0)

    def test_empty_expenses(self):
        """Empty expense list returns empty dict."""
        balances = net_balances([])
        self.assertEqual(balances, {})


if __name__ == "__main__":
    unittest.main()
