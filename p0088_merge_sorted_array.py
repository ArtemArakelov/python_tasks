class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """Объединить два отсортированных массива в первом, используя его свободный хвост."""
        while n:
            n -= 1
            value = nums2[n]
            while m and nums1[m - 1] > value:
                nums1[m + n] = nums1[m - 1]
                m -= 1
            nums1[m + n] = value
