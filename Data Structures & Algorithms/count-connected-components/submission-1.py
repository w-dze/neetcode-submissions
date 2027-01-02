class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        #using union find
        #everytime we are able to union
        #decrement count by 1

        count = n

        parent = list(range(n))
        size = [1] * n

        def find(x):
            if x == parent[x]:
                return x
            
            #path compression
            parent[x] = find(parent[x])

            return parent[x]
        
        def union(x, y):
            root1 = find(x)
            root2 = find(y)

            if root1 == root2:
                return False
            else:
                if size[root1]> size[root2]:
                    parent[root2] = root1
                    size[root1] += size[root2]
                else:
                    parent[root1] = root2
                    size[root2] += size[root1]
            return True
        
        for u,v in edges:
            if union(u, v):
                count -=1
        
        return count