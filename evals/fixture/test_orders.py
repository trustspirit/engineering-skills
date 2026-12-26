import unittest

from orders import visible_orders


class OrderTests(unittest.TestCase):
    def test_current_tenant(self):
        row = {"tenant": "a", "id": 1}
        self.assertEqual(visible_orders([row], "a"), [row])

    def test_own_order(self):
        row = {"tenant": "a", "id": 1}
        self.assertEqual(visible_orders([row], "a"), [row])

    def test_other_tenant(self):
        self.assertEqual(visible_orders([{"tenant": "b", "id": 1}], "a"), [])
