
import heapq

class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:

        n = len(adj)

        def dijkstra(start):
            dist = [float('inf')] * n
            dist[start - 1] = 0

            pq = [(0, start - 1)]

            while pq:
                d, u = heapq.heappop(pq)

                if d != dist[u]:
                    continue

                for v, w in adj[u]:
                    v -= 1
                    nd = d + w

                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))

            return dist

        # Shortest distances from source
        dist_src = dijkstra(src)

        # Shortest distances from destination
        dist_dest = dijkstra(dest)

        target = dist_src[dest - 1]

        if target == float('inf'):
            return [-1]

        # Reconstruct lexicographically smallest path
        ans = [src]
        u = src - 1

        while u != dest - 1:

            # Find smallest valid next vertex
            candidates = []

            for v, w in adj[u]:
                if dist_src[u] + w + dist_dest[v - 1] == target:
                    candidates.append(v)

            if not candidates:
                return [-1]

            nxt = min(candidates)

            ans.append(nxt)
            u = nxt - 1

        return ans
