class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent = list(range(len(edges)+1))
        size = [1] * (len(edges)+1)

        def find(x):
            if x == parent[x]:
                return x
            
            #path compression
            parent[x] = find(parent[x])

            return parent[x]
        
        def union (x, y):
            root1 = find(x)
            root2 = find(y)

            if root1 == root2:
                return False
            else:
                if size[root1] >= size[root2]:
                    parent[root2] = root1
                    size[root1] += size[root2]
                else:
                    parent[root1] = root2
                    size[root2]+= size[root1]
            return True
        
        #if union returns False -> means there will be a cycle
        for u,v in edges:
            if not union(u,v):
                return [u,v]

