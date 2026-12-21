class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """Проверить, можно ли перестановкой символов получить вторую строку из первой."""
        from collections import Counter

        return Counter(s) == Counter(t)
