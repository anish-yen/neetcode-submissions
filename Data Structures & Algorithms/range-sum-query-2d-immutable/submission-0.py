from typing import List


class NumMatrix:
    def __init__(self, matrix: List[List[int]]):
        m, n = len(matrix), len(matrix[0])
        self.prefix = [[0] * (n + 1) for _ in range(m + 1)]

        for r in range(m):
            for c in range(n):
                self.prefix[r + 1][c + 1] = (
                    matrix[r][c]
                    + self.prefix[r][c + 1]  # rectangle above
                    + self.prefix[r + 1][c]  # rectangle to the left
                    - self.prefix[r][c]      # overlap counted twice
                )

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        return (
            self.prefix[row2 + 1][col2 + 1]  # start with the full rectangle
            - self.prefix[row1][col2 + 1]    # remove the rows above
            - self.prefix[row2 + 1][col1]    # remove the columns to the left
            + self.prefix[row1][col1]        # add back the overlap
        )