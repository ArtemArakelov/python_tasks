class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        """Найти отсутствующие числа от 1 до длины массива. Разрешено менять порядок элементов."""
        for i in range(len(nums)):
            while nums[i] != i + 1:
                dest = nums[i] - 1
                if nums[dest] == nums[i]:
                    break
                nums[i], nums[dest] = nums[dest], nums[i]
        return [pos for pos, x in enumerate(nums, 1) if pos != x]
