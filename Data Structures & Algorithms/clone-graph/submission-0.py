"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        seen = {}
        
        def dfs(node):
            if node is None:
                return None
            # if node already created just return its address
            if node.val in seen:
                return seen[node.val]

            # otherwise make new one
            copy_node = Node(node.val)
            # add it to seen, store its address
            seen[node.val] = copy_node

            for neighbor in node.neighbors:
                n = dfs(neighbor)
                copy_node.neighbors.append(n)

            print(f"val={copy_node.val} | neighbors={copy_node.neighbors}")
            
            return copy_node

        return dfs(node)