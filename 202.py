"""Happy Number.
Сложность по времени: O(logn)
Сложность по памяти: О(logn)"""


class Solution:
    def isHappy(self, n: int) -> bool:
        def sum_squares_dig(a: int) -> int:
            summ = 0
            while a > 0:
                summ += (a % 10) * (a % 10)
                a //= 10
            return summ


        seen = set()
        while True:
            n = sum_squares_dig(n)
            if n == 1:
                return True
            if n in seen:
                return False
            seen.add(n)


# s = Solution()
# print(s.isHappy(19))
# print(s.isHappy(2))
# print(s.isHappy(7))