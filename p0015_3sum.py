class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        """Вернуть все уникальные тройки чисел с суммой ноль."""
        from collections import Counter

        freq = Counter(nums)
        keys = sorted(freq)
        triples = []
        for i, a in enumerate(keys):
            if a > 0:
                break
            for j in range(i, len(keys)):
                b = keys[j]
                c = -a - b
                if c < b:
                    break
                if freq[b] < 1 + (a == b):
                    continue
                if freq[c] >= 1 + (b == c) + (a == c):
                    triples.append([a, b, c])
        return triples
