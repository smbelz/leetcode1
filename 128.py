"""Longest Consecutive Sequence.
Сложность по времени: О(n)
Сложность по времени: О(n)"""


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums = set(nums)
        maxi = 0
        for num in nums:
            if num - 1 not in nums:
                cnt = 1
                while num + cnt in nums:
                    cnt += 1
                maxi = max(maxi, cnt)
        return maxi


# s = Solution()
# print(s.longestConsecutive([100,4,200,1,3,2]))