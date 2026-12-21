class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        """Найти единственное число без пары за один проход с постоянной дополнительной памятью."""
        from functools import reduce
        from operator import xor

        return reduce(xor, nums)
