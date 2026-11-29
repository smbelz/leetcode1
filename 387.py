"""First Unique Character in a String.
Сложность по времени: O(n)
Сложность по памяти: О(n)"""


from collections import Counter


class Solution:
    def firstUniqChar(self, s: str) -> int:
        counter = Counter(s)
        for i, ch in enumerate(s):
            if counter[ch] == 1:
                return i
        return -1


# s = Solution()
# print(s.firstUniqChar("loveleetcode"))