class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        end = len(nums)
        cursor = 0
        while cursor < end:
            if nums[cursor] == val:
                end -= 1
                nums[cursor] = nums[end]
            else:
                cursor += 1
        return end
