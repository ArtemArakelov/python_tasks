class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        from functools import reduce
        from operator import xor

        return reduce(xor, nums)
