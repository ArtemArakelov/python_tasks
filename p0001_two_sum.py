class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        """Найти индексы двух разных элементов с заданной суммой."""
        positions = {x: i for i, x in enumerate(nums)}
        for i, x in enumerate(nums):
            j = positions.get(target - x)
            if j is not None and j != i:
                return [i, j]
        return []
