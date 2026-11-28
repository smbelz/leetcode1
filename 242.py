"""Valid Anagram.
Сложность: О(n+m), где n и m - длины строк"""


from collections import Counter


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)


# s = Solution()
# print(s.isAnagram("anagram", "nagaram"))