class Solution:
    def isHappy(self, n: int) -> bool:
        """Проверить, приведёт ли повторение суммы квадратов цифр к единице."""
        def step(x):
            total = 0
            while x:
                x, digit = divmod(x, 10)
                total += digit * digit
            return total

        slow, fast = n, step(n)
        while slow != fast:
            slow = step(slow)
            fast = step(step(fast))
        return fast == 1
