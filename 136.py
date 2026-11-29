"""Single Number.
Сложность по времени: O(n)
Сложность по памяти: О(n)"""


class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        seen = set()
        for i in nums:
            if i in seen:
                seen.remove(i)
            else:
                seen.add(i)
        number = seen.pop()
        return number


# s = Solution()
# print(s.singleNumber([4,1,2,1,2]))