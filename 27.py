"""Remove Element.
Сложность по времени: O(n^2)
Сложность по памяти: O(1)"""


class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        i = 0
        while i < len(nums):
            if nums[i] == val:
                del nums[i]
            else:
                i += 1
        return len(nums)


# s = Solution()
# print(s.removeElement([3,2,2,3], 3))