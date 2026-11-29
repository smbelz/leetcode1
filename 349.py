"""Intersection of Two Arrays.
Сложность по времени: О(n+m), где n и m - размеры списков
Сложность по памяти: О(n+m)"""


class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        return list(set(nums1).intersection(set(nums2)))


# s = Solution()
# print(s.intersection([4,9,5], [9,4,9,8,4]))