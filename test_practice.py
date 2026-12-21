import unittest
from importlib import import_module
from itertools import combinations, product
from pathlib import Path


def solve(number):
    file = next(Path(__file__).parent.glob(f"p{number:04}_*.py"))
    return import_module(file.stem).Solution()


class Practice(unittest.TestCase):
    def test_sums(self):
        pair, triple, count = solve(1), solve(15), solve(560)
        self.assertCountEqual(pair.twoSum([5, 5], 10), [0, 1])
        self.assertCountEqual(pair.twoSum([3, 2, 4], 6), [1, 2])
        for seq in product(range(-2, 3), repeat=5):
            expected = {tuple(sorted(t)) for t in combinations(seq, 3) if sum(t) == 0}
            self.assertCountEqual(map(tuple, triple.threeSum(list(seq))), expected)
            sums = [sum(seq[i:j]) for i, j in combinations(range(6), 2)]
            for k in (-1, 0, 2):
                self.assertEqual(count.subarraySum(list(seq), k), sums.count(k))

    def test_repeats(self):
        duplicate, nearby = solve(217), solve(219)
        for seq in product(range(3), repeat=5):
            gaps = [j-i for i, j in combinations(range(5), 2) if seq[i] == seq[j]]
            self.assertEqual(duplicate.containsDuplicate(list(seq)), bool(gaps))
            for k in range(6):
                self.assertEqual(nearby.containsNearbyDuplicate(list(seq), k),
                                 any(g <= k for g in gaps))
        self.assertFalse(duplicate.containsDuplicate([1, 2, 3]))

    def test_arrays(self):
        compact, remove, merge = solve(26), solve(27), solve(88)
        for seq in product(range(3), repeat=5):
            a = sorted(seq)
            size = compact.removeDuplicates(a)
            self.assertEqual(a[:size], sorted(set(seq)))
            a = list(seq)
            size = remove.removeElement(a, 1)
            self.assertCountEqual(a[:size], [x for x in seq if x != 1])
            for m in range(6):
                a = sorted(seq[:m]) + [0] * (5-m)
                self.assertIsNone(merge.merge(a, m, sorted(seq[m:]), 5-m))
                self.assertEqual(a, sorted(seq))

    def test_words(self):
        groups = solve(49).groupAnagrams(["rat", "", "art", "tar", "a", ""])
        self.assertCountEqual([sorted(g) for g in groups], [["art", "rat", "tar"], ["a"], ["", ""]])
        self.assertTrue(solve(242).isAnagram("tea", "eat"))
        self.assertFalse(solve(242).isAnagram("aa", "ab"))
        self.assertEqual(solve(387).firstUniqChar("aabb"), -1)
        self.assertEqual(solve(387).firstUniqChar("abac"), 1)

    def test_numbers(self):
        self.assertEqual(solve(118).generate(6)[-1], [1, 5, 10, 10, 5, 1])
        self.assertEqual(solve(128).longestConsecutive([3, -1, 1, 0, 1, 9]), 3)
        self.assertEqual(solve(136).singleNumber([2, -3, 2]), -3)
        self.assertTrue(solve(202).isHappy(19))
        self.assertFalse(solve(202).isHappy(4))
        self.assertEqual(solve(268).missingNumber([3, 2, 0]), 1)
        self.assertEqual(solve(448).findDisappearedNumbers([2, 3, 2, 3]), [1, 4])

    def test_counts(self):
        a, b = [5, 2, 5, 1, 2, 5], [2, 2, 2, 5]
        self.assertCountEqual(solve(347).topKFrequent(a, 2), [2, 5])
        self.assertCountEqual(solve(349).intersection(a, b), [2, 5])
        self.assertCountEqual(solve(350).intersect(a, b), [2, 2, 5])
