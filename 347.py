"""Top K Frequent Elements.
Сложность по времени: О(n+klogk), n - длина списка, k - количество различных ключей
Сложность по памяти: О(k)"""


from collections import defaultdict


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        d_nums = defaultdict(int)
        for num in nums:
            d_nums[num] += 1
        sorted_items = sorted(d_nums.items(), key=lambda item: item[1], reverse=True)
        return [num for num, freq in sorted_items[:k]]


# s = Solution()
# print(s.topKFrequent([1,1,1,2,2,3], 2))
# print(s.topKFrequent([1,2,1,2,1,2,3,1,3,2], 2))