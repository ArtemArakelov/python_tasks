class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        from collections import Counter
        from itertools import accumulate

        wanted = Counter()
        matches = 0
        for total in accumulate(nums, initial=0):
            matches += wanted[total]
            wanted[total + k] += 1
        return matches
