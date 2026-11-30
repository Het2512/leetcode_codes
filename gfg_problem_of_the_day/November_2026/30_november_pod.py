
class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:

        MOD = 10**9 + 7
        memo = {}

        def dfs(node):

            if node == v:
                return 1

            if node in memo:
                return memo[node]

            ways = 0

            for neighbour in adj[node]:
                ways += dfs(neighbour)
                ways %= MOD

            memo[node] = ways

            return ways

        return dfs(u)
