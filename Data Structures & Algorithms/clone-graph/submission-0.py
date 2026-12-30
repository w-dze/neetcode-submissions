"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # {original node: cloned node}
        clones = {}

        def dfs(curr):
            if curr is None:
                return curr
            if curr in clones.keys():
                return clones[curr]
            
            clone = Node(curr.val)
            clones[curr] = clone

            for nodes in curr.neighbors:
                neighbor_clone = dfs(nodes)
                clone.neighbors.append(neighbor_clone)
            
            return clone
        
        return dfs(node)