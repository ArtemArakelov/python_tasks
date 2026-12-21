class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        """Разбить слова на группы с одинаковыми наборами букв и их частотами."""
        from collections import Counter, defaultdict

        groups = defaultdict(list)
        for word in strs:
            key = frozenset(Counter(word).items())
            groups[key].append(word)
        return list(groups.values())
