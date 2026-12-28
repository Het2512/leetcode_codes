
class Solution:
    def isTree(self, V: int, edges: list[list[int]]) -> bool:

        # A tree must have exactly V-1 edges
        if len(edges) != V - 1:
            return False

        # Build adjacency list
        adj = [[] for _ in range(V)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        # DFS
        visited = set()

        def dfs(node):
            visited.add(node)

            for neighbor in adj[node]:
                if neighbor not in visited:
                    dfs(neighbor)

        dfs(0)

        # Check if all vertices are connected
        return len(visited) == V
