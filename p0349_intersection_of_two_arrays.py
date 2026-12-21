class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        """Перечислить общие значения двух массивов без повторов."""
        available = set(nums2)
        common = []
        for x in nums1:
            if x in available:
                common.append(x)
                available.remove(x)
        return common
