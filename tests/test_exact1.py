"""Settlement scenario and validity checks for the cached exact1 solver."""

import unittest

from settle_expenses import settle_expenses
from tests.settlement_method_checks import check_standard_csv_cases


class TestExact1(unittest.TestCase):
    def test_empty_input(self):
        self.assertEqual(settle_expenses([], method="exact1"), [])

    def test_standard_csv_cases(self):
        check_standard_csv_cases(self, method="exact1")


if __name__ == "__main__":
    unittest.main()
