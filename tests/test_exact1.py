"""Settlement scenario and validity checks for the cached exact1 solver."""

import unittest

from tests.settlement_method_checks import SettlementMethodTestsMixin, check_standard_csv_cases


class TestExact1(SettlementMethodTestsMixin, unittest.TestCase):
    """Run the shared scenarios and settlement checks with exact1."""

    methods = ("exact1",)

    def test_standard_csv_cases(self):
        check_standard_csv_cases(self, method="exact1")


if __name__ == "__main__":
    unittest.main()
