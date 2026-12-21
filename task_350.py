class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        from collections import Counter

        shared = Counter(nums1) & Counter(nums2)
        return list(shared.elements())
