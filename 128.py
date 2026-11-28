"""Longest Consecutive Sequence.
Сложность: О(n)"""


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        set_nums = set(nums)
        maxi = 0
        for num in nums:
            if num - 1 not in set_nums:
                cnt = 1
                while num + cnt in set_nums:
                    cnt += 1
                maxi = max(maxi, cnt)
        return maxi


# s = Solution()
# print(s.longestConsecutive([100,4,200,1,3,2]))