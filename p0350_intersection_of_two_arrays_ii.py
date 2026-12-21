class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        """Для каждого общего числа сохранить меньшую из двух кратностей."""
        from collections import Counter

        shared = Counter(nums1) & Counter(nums2)
        return list(shared.elements())
