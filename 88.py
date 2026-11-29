"""Merge Sorted Array.
Сложность по времени: О(n+m)
Сложность по памяти: О(1)"""


class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        i = m - 1
        j = n - 1
        current_index = m + n - 1
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[current_index] = nums1[i]
                i -= 1
            else:
                nums1[current_index] = nums2[j]
                j -= 1
            current_index -= 1


# s = Solution()
# print(s.merge([1,2,3,0,0,0], 3, [2, 5, 6], 3))
