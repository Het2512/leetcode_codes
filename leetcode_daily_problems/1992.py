
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:

        m = len(land)
        n = len(land[0])

        ans = []

        def dfs(r, c):

            land[r][c] = 0

            bottom = r
            right = c

            # Explore downward
            if r + 1 < m and land[r + 1][c] == 1:
                b, rt = dfs(r + 1, c)
                bottom = max(bottom, b)
                right = max(right, rt)

            # Explore right
            if c + 1 < n and land[r][c + 1] == 1:
                b, rt = dfs(r, c + 1)
                bottom = max(bottom, b)
                right = max(right, rt)

            return bottom, right

        for i in range(m):
            for j in range(n):

                if land[i][j] == 1:

                    bottom, right = dfs(i, j)

                    ans.append([i, j, bottom, right])

        return ans
