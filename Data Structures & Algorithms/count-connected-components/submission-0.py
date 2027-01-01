class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        #similar to last problem
        #except when we are done with one node
        #we move on to see which hasn't been visited yet
        #and continue
        count = 0

        adjacency = {i : [] for i in range(n)}

        for u, v in edges:
            adjacency[u].append(v)
            adjacency[v].append(u)
        
        visited = set()

        def dfs(node):
            if node in visited:
                return
            
            visited.add(node)

            for neighbor in adjacency[node]:
                dfs(neighbor)
                    
        for node in adjacency:
            if node not in visited:
                count +=1
                dfs(node)
        
        return count
        