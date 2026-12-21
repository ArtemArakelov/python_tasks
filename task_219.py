class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        window = set()
        for right, x in enumerate(nums):
            if right > k:
                window.remove(nums[right - k - 1])
            if x in window:
                return True
            window.add(x)
        return False
