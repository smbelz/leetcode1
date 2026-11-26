"""Pascal Triangle.
Сложность: О()"""


class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        row = [1]
        for i in range(1, numRows):
            yield row
            row = [1] + [row[i] + row[i + 1] for i in range(1, numRows - 1)] + [1]


s = Solution()
print(s.generate(5))