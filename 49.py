"""Group Anagrams.
Сложность по времени: О(n*mlogm), n - количество строк, m - максимальная из длин этих строк
Сложность по памяти: O(L+n), L - длины всех строк"""
from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)
        for s in strs:
            groups["".join(sorted(s))].append(s)
        return list(groups.values())


# s = Solution()
# print(s.groupAnagrams(["eat","tea","tan","ate","nat","bat"]))