"""Find All Numbers Disappeared in an Array.
Сложность по времени: О(n)
Сложность по памяти: О(n)"""


class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        seen = set(nums)
        res = [x for x in range(1, len(nums) + 1) if x not in seen]
        return res


# s = Solution()
# print(s.findDisappearedNumbers([1,1]))