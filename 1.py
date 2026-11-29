"""Two Sum.
Сложность по времени: O(n)
Сложность по памяти: O(n)"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen_elem = {}
        for i in range(len(nums)):
            need = target - nums[i]
            if need in seen_elem:
                return [seen_elem[need], i]
            seen_elem[nums[i]] = i


# s = Solution()
# print(s.twoSum([2, 7, 11, 15], 9))