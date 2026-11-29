"""Remove Duplicates from Sorted Array.
Сложность по времени: O(n^2)
Сложность по памяти: O(1)"""


class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i = 1
        while i < len(nums):
            if nums[i] == nums[i - 1]:
                del nums[i]
            else:
                i += 1
        return len(nums)


# s = Solution()
# print(s.removeDuplicates([1,1,2]))