import unittest

from app import make_greeting


class MakeGreetingTests(unittest.TestCase):
    def test_greets_name(self):
        self.assertEqual(make_greeting("Ada"), "Hello, Ada!")

    def test_strips_whitespace(self):
        self.assertEqual(make_greeting("  Ada  "), "Hello, Ada!")

    def test_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            make_greeting("   ")


if __name__ == "__main__":
    unittest.main()
