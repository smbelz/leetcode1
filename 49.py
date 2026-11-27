"""Group Anagrams.
Сложность: О()"""
from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)
        for s in strs:
            groups["".join(sorted(s))].append(s)
        return list(groups.values())


# s = Solution()
# print(s.groupAnagrams(["eat","tea","tan","ate","nat","bat"]))