"""Pascal Triangle.
Сложность по времени: О(n^2)
Сложность по времени: О(n^2)"""


class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        def iter():
            row = [1]
            for i in range(numRows):
                yield row
                row = [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]
        return list(iter())


# s = Solution()
# print(list(s.generate(5)))