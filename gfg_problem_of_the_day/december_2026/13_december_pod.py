
class Solution:
    def longestCycle(self, adj: list[list[int]]) -> int:
        
        n = len(adj)
        visited = [False] * n
        ans = -1

        for i in range(n):

            if visited[i]:
                continue

            curr = i
            path = {}
            step = 0

            while curr != -1 and not visited[curr]:

                visited[curr] = True
                path[curr] = step

                step += 1

                if not adj[curr]:
                    curr = -1
                else:
                    curr = adj[curr][0]

            # Check whether we found a cycle
            if curr != -1 and curr in path:

                cycle_length = step - path[curr]
                ans = max(ans, cycle_length)

        return ans
