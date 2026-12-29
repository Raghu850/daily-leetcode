from typing import List


class Solution:
    def minScoreTriangulation(self, values: List[int]) -> int:
        n = len(values)
        dp = [[0] * n for _ in range(n)]

        # span = j - i; we need at least 3 vertices (span >= 2) to form a triangle
        for span in range(2, n):
            for i in range(n - span):
                j = i + span
                best = float("inf")
                base_prod = values[i] * values[j]

                for k in range(i + 1, j):
                    cost = dp[i][k] + dp[k][j] + base_prod * values[k]
                    if cost < best:
                        best = cost

                dp[i][j] = int(best)

        return dp[0][n - 1]