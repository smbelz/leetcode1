"""Missing Number.
Сложность по времени: О(1)
Сложность по памяти: О(1)"""


class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        sum_arithmetic_progression = n * (n + 1) // 2
        sum_nums = sum(nums)
        return sum_arithmetic_progression - sum_nums


# s = Solution()
# print(s.missingNumber([0,1]))