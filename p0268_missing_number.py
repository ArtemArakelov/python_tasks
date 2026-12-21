class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        """Найти пропущенное число из диапазона от нуля до длины массива включительно."""
        missing = len(nums)
        for index, value in enumerate(nums):
            missing ^= index ^ value
        return missing
