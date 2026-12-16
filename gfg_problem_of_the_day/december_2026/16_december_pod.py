
class Solution:
    def isEulerCircuit(self, adj):
        
        n = len(adj)
        
        # Step 1: Count vertices with odd degree
        odd = 0
        
        for i in range(n):
            if len(adj[i]) % 2 != 0:
                odd += 1
        
        # Step 2: Check number of odd degree vertices
        if odd != 0 and odd != 2:
            return 0
        
        # Step 3: Find a vertex having non-zero degree
        start = -1
        
        for i in range(n):
            if len(adj[i]) > 0:
                start = i
                break
        
        # Graph has no edges
        if start == -1:
            return 2
        
        # Step 4: BFS to check connectivity
        visited = [False] * n
        
        queue = [start]
        visited[start] = True
        
        while queue:
            node = queue.pop(0)
            
            for neighbor in adj[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)
        
        # Step 5: Check all non-isolated vertices are visited
        for i in range(n):
            if len(adj[i]) > 0 and not visited[i]:
                return 0
        
        # Step 6: Return answer
        if odd == 0:
            return 2
        else:
            return 1
