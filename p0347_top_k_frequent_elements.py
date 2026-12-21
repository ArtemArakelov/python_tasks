class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        """Вернуть k наиболее частых значений массива."""
        from collections import Counter, defaultdict

        by_count = defaultdict(list)
        for number, count in Counter(nums).items():
            by_count[count].append(number)

        answer = []
        for count in sorted(by_count, reverse=True):
            answer.extend(by_count[count])
            if len(answer) >= k:
                break
        return answer[:k]
