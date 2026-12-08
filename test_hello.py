import unittest

from hello import greet


class GreetTest(unittest.TestCase):
    def test_greet_returns_expected_message(self):
        self.assertEqual(greet("小明"), "你好，小明！欢迎来到 Polylogue。")


if __name__ == "__main__":
    unittest.main()
