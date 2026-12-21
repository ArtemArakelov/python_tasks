class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        """Проверить, встречается ли какое-либо значение дважды или чаще."""
        unique = set()
        for x in nums:
            if x in unique:
                return True
            unique.add(x)
        return False
