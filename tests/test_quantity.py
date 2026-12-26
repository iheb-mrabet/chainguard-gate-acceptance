import unittest
from src.quantity import parse_quantity


class QuantityContract(unittest.TestCase):
    def test_decimals(self):
        for raw, expected in (("42", 42), ("-5", -5), ("0", 0), (" 7 ", 7)):
            with self.subTest(raw=raw):
                self.assertEqual(parse_quantity(raw), expected)

    def test_expression_rejected(self):
        with self.assertRaises((ValueError, SyntaxError)):
            parse_quantity("1+2")


if __name__ == "__main__":
    unittest.main()
