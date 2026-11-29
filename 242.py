"""Valid Anagram.
Сложность по времени: О(n+m), где n и m - длины строк
Сложность по памяти: О(n+m)"""


from collections import Counter


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)


# s = Solution()
# print(s.isAnagram("anagram", "nagaram"))