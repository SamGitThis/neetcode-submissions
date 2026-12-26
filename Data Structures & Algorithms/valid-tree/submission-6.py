from collections import defaultdict
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if n != len(edges)+1:
            return False

        tree = defaultdict(list)
        for start, end in edges:
            tree[start].append(end)
            tree[end].append(start)

        visited = set()
        def dfs(node, parent):
            if node in visited:
                return False
            
            visited.add(node)
            
            for nei in tree[node]:
                if nei != parent:
                    if not dfs(nei, node):
                        return False

            return True

        if not dfs(0, -1) or len(visited) != n:
            return False
        return True