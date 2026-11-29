"""Contains Duplicate II.
Сложность по времени: O(n)
Сложность по памяти: О(n)"""


class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        seen = {}
        for i in range(len(nums)):
            if nums[i] in seen:
                if i - seen[nums[i]] <= k:
                    return True
            seen[nums[i]] = i
        return False


# s = Solution()
# print(s.containsNearbyDuplicate([1,2,3,1,2,3], 2))
# print(s.containsNearbyDuplicate([1,2,3,1], 3))
# print(s.containsNearbyDuplicate([1,0,1,1], 1))