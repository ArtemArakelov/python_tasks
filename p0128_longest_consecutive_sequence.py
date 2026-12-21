class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        """Найти длину самой длинной цепочки последовательных целых без сортировки."""
        pool = set(nums)
        best = 0
        while pool:
            pivot = pool.pop()
            lo = hi = pivot
            while lo - 1 in pool:
                lo -= 1
                pool.remove(lo)
            while hi + 1 in pool:
                hi += 1
                pool.remove(hi)
            best = max(best, hi - lo + 1)
        return best
