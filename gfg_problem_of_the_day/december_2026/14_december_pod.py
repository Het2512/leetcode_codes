
class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:

        adj = [[] for _ in range(n + 1)]
        rev = [[] for _ in range(n + 1)]

        # Build original and reversed graphs
        for u, v in gates:
            adj[u].append(v)
            rev[v].append(u)

        # Step 1: Find finishing order using DFS
        visited = [False] * (n + 1)
        order = []

        for start in range(1, n + 1):

            if visited[start]:
                continue

            visited[start] = True
            stack = [(start, 0)]

            while stack:
                u, i = stack[-1]

                if i < len(adj[u]):
                    v = adj[u][i]
                    stack[-1] = (u, i + 1)

                    if not visited[v]:
                        visited[v] = True
                        stack.append((v, 0))

                else:
                    order.append(u)
                    stack.pop()

        # Step 2: Find SCCs using reversed graph
        visited = [False] * (n + 1)
        component = [-1] * (n + 1)
        sizes = []

        for start in reversed(order):

            if visited[start]:
                continue

            comp_id = len(sizes)
            size = 0

            stack = [start]
            visited[start] = True

            while stack:
                u = stack.pop()
                component[u] = comp_id
                size += 1

                for v in rev[u]:
                    if not visited[v]:
                        visited[v] = True
                        stack.append(v)

            sizes.append(size)

        # Step 3: Find SCCs having outgoing edges
        outdegree = [False] * len(sizes)

        for u, v in gates:
            if component[u] != component[v]:
                outdegree[component[u]] = True

        # Step 4: Count sink SCCs
        sink = -1
        count = 0

        for i in range(len(sizes)):
            if not outdegree[i]:
                sink = i
                count += 1

        # Only one sink SCC means all its rooms are reachable
        if count == 1:
            return sizes[sink]

        return 0
