"""Intersection of Two Arrays II.
Сложность: О(n+m), n и m - длины списков
Сложность по памяти: О(n)"""


from collections import Counter


class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        cnt = Counter(nums1)
        res = []
        for num in nums2:
            if cnt[num] > 0:
                res.append(num)
                cnt[num] -= 1
        return res


s = Solution()
print(s.intersect([1,2,2,1], [2,2]))
print(s.intersect([4,9,5], [9,4,9,8,4]))
