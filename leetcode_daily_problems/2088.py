
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:

        m, n = len(grid), len(grid[0])

        def count(grid):

            dp = [[0] * n for _ in range(m)]
            ans = 0

            # Process from bottom to top
            for i in range(m - 1, -1, -1):
                for j in range(n):

                    if grid[i][j] == 0:
                        continue

                    dp[i][j] = 1

                    if i + 1 < m and 0 < j < n - 1:
                        dp[i][j] += min(
                            dp[i + 1][j - 1],
                            dp[i + 1][j],
                            dp[i + 1][j + 1]
                        )

                    ans += dp[i][j] - 1

            return ans

        # Count normal pyramids
        normal = count(grid)

        # Reverse rows to count inverse pyramids
        inverse = count(grid[::-1])

        return normal + inverse
