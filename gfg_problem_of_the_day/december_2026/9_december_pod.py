
class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        n = len(adj)
        INF = float('inf')

        # Create adjacency and distance matrices
        dist = [[INF] * n for _ in range(n)]
        graph = [[INF] * n for _ in range(n)]

        for i in range(n):
            dist[i][i] = 0
            graph[i][i] = 0

        for u in range(n):
            for v, w in adj[u]:
                graph[u][v] = min(graph[u][v], w)
                dist[u][v] = min(dist[u][v], w)

        ans = INF

        # Floyd-Warshall algorithm
        for k in range(n):

            # Check for a cycle before updating distances
            for i in range(k):
                for j in range(i + 1, k):
                    if graph[i][k] != INF and graph[k][j] != INF:
                        ans = min(
                            ans,
                            dist[i][j] + graph[i][k] + graph[k][j]
                        )

            # Update shortest paths
            for i in range(n):
                for j in range(n):
                    dist[i][j] = min(
                        dist[i][j],
                        dist[i][k] + dist[k][j]
                    )

        return int(ans)
