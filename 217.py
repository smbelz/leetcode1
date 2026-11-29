"""Contains Duplicate.
Сложность по времени: O(n)
Сложность по памяти: О(n)"""


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        if len(nums) > len(set(nums)):
            return True
        return False


# s = Solution()
# print(s.containsDuplicate([1,1,1,3,3,4,3,2,4,2]))