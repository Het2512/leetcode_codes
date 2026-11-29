
from collections import deque

class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:

        n = len(adj)

        visited = [False] * n
        q = deque()

        q.append((u, 0))
        visited[u] = True

        while q:
            node, dist = q.popleft()

            if node == v:
                return dist

            for neighbour in adj[node]:
                if not visited[neighbour]:
                    visited[neighbour] = True
                    q.append((neighbour, dist + 1))

        return -1
