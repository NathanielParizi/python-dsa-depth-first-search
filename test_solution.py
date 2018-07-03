import unittest

from solution import depth_first


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(depth_first([[1, 2], [3], [3], [0]], 0), [0, 1, 3, 2])

    def test_case_2(self):
        self.assertEqual(depth_first([[], [1]], 1), [1])


if __name__ == "__main__":
    unittest.main()
