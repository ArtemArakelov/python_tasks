class Solution:
    def firstUniqChar(self, s: str) -> int:
        """Вернуть индекс первого символа без повторов или −1."""
        positions = {}
        for i, letter in enumerate(s):
            positions[letter] = None if letter in positions else i
        return next((i for i in positions.values() if i is not None), -1)
