import unittest 
from age import categorize_by_age

class TestAgeCategorization(unittest.TestCase):
    def test_child_category(self):
        self.assertEqual(categorize_by_age(5), "Child")
        self.assertEqual(categorize_by_age(9), "Child")

        self.assertEqual(categorize_by_age(50), "Adult")

#python -m unittest test_age -v