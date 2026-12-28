
from collections import deque

class Solution:
    def isCycle(self, adj: list) -> bool:
        V = len(adj)
        visited = [False] * V

        for i in range(V):
            if not visited[i]:
                q = deque()
                q.append((i, -1))
                visited[i] = True

                while q:
                    node, parent = q.popleft()

                    for neighbor in adj[node]:

                        if not visited[neighbor]:
                            visited[neighbor] = True
                            q.append((neighbor, node))

                        elif neighbor != parent:
                            return True

        return False
