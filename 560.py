"""Subarray Sum Equals K.
Сложность по времени: О(n)
Сложность по памяти: О(n)"""


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        cnt = 0
        summ = 0
        d = {0: 1}
        for num in nums:
            summ += num
            if summ - k in d:
                cnt += d[summ - k]
            if summ not in d:
                d[summ] = 1
            else:
                d[summ] += 1
        return cnt


# s = Solution()
# print(s.subarraySum([1, 1, 1], 2))