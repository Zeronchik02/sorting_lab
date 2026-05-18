import unittest
import random
from sorting import merge_sort, quick_sort

class TestSortingAlgorithms(unittest.TestCase):

    def test_empty_list(self):
        self.assertEqual(merge_sort([]), [])
        self.assertEqual(quick_sort([]), [])

    def test_already_sorted(self):
        arr = [1, 2, 3, 4, 5]
        self.assertEqual(merge_sort(arr), [1, 2, 3, 4, 5])
        self.assertEqual(quick_sort(arr), [1, 2, 3, 4, 5])


    def test_reverse_sorted(self):
        arr = [5, 4, 3, 2, 1]
        self.assertEqual(merge_sort(arr), [1, 2, 3, 4, 5])
        self.assertEqual(quick_sort(arr), [1, 2, 3, 4, 5])

    def test_with_duplicates(self):
        arr = [3, -1, 3, 0, -1, 2]
        expected = [-1, -1, 0, 2, 3, 3]
        self.assertEqual(merge_sort(arr), expected)
        self.assertEqual(quick_sort(arr), expected)

    def test_random_large(self):
        arr = [random.randint(-1000, 1000) for _ in range(100)]
        expected = sorted(arr)
        self.assertEqual(merge_sort(arr), expected)
        self.assertEqual(quick_sort(arr), expected)

if __name__ == '__main__':
    unittest.main()