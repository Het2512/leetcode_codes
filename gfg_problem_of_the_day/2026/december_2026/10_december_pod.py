
class Solution:
    def shortCycle(self, adj: list[list[int]]) -> int:
        from collections import deque

        V = len(adj)
        ans = float('inf')

        for src in range(V):
            dist = [-1] * V
            parent = [-1] * V

            q = deque([src])
            dist[src] = 0

            while q:
                u = q.popleft()

                for v in adj[u]:

                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        parent[v] = u
                        q.append(v)

                    elif parent[u] != v:
                        ans = min(ans, dist[u] + dist[v] + 1)

        return ans if ans != float('inf') else -1
