class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        """Сжать отсортированный массив на месте и вернуть длину префикса без повторов."""
        from itertools import groupby

        size = 0
        for key, _ in groupby(nums):
            nums[size] = key
            size += 1
        return size
