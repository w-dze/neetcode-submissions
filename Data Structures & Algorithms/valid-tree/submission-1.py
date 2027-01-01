class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #a valid tree must have exactly n - 1 edges
        if n - 1 != len(edges):
            return False
            
        adjacency = {i : [] for i in range(n)}
        
        #undirected graph so we have to add both edges
        for u, v in edges:
            adjacency[u].append(v)
            adjacency[v].append(u)
        
        visited = set()
        
        def dfs(node, parent):
            if node in visited:
                return False
            
            visited.add(node)

            for n in adjacency[node]:
                if n == parent:
                    continue
                if not dfs(n, node):
                    return False
            
            return True

        #we use -1 becuase 0 does not have a parent
        return dfs(0, -1) and len(visited) == n
        
