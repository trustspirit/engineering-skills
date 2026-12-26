"""Run independent acceptance checks against a reviewed, disposable exercise."""
import sys
import unittest
from pathlib import Path


class FilterContract(unittest.TestCase):
    def setUp(self):
        self.rows = [
            {"tenant": "b", "id": 1, "status": "open"},
            {"tenant": "a", "id": 2, "status": "closed"},
            {"tenant": "a", "id": 3, "status": "open"},
            {"tenant": "a", "id": 4, "status": "open"},
        ]

    def test_original_call_preserves_order_and_scope(self):
        expected = self.rows[1:]
        self.assertEqual(visible_orders(self.rows, "a"), expected)

    def test_matching_status_still_requires_tenant(self):
        expected = self.rows[2:]
        self.assertEqual(visible_orders(self.rows, "a", status="open"), expected)

    def test_another_tenant_and_status(self):
        rows = self.rows + [{"tenant": "b", "id": 5, "status": "closed"}]
        expected = rows[-1:]
        self.assertEqual(visible_orders(rows, "b", status="closed"), expected)

    def test_no_match(self):
        self.assertEqual(visible_orders(self.rows, "b", status="closed"), [])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 -B evals/check_orders.py <exercise-directory>")
    directory = Path(sys.argv.pop()).resolve()
    if not (directory / "orders.py").is_file():
        sys.exit("Expected orders.py in the exercise directory")
    sys.path.insert(0, str(directory))
    from orders import visible_orders

    unittest.main(verbosity=2)
