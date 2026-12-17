import unittest
from datetime import date

import luna


class AgeTest(unittest.TestCase):
    def test_new_moon(self):
        self.assertAlmostEqual(luna.age(date(2000, 1, 6)), 0)


if __name__ == "__main__":
    unittest.main()
