class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        from itertools import groupby

        size = 0
        for key, _ in groupby(nums):
            nums[size] = key
            size += 1
        return size
