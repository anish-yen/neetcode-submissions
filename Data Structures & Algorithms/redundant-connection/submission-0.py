from collections import defaultdict
from typing import List


class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # Each node maps to a list of its neighbors.
        from collections import defaultdict

        graph = defaultdict(list)

        def can_reach(curr: int, target: int, visited: set[int]) -> bool:
            if curr == target:
                return True
            visited.add(curr)
            for nxt in graph[curr]:
                if nxt not in visited and can_reach(nxt, target, visited):
                    return True
            return False

        for u, v in edges:
            if graph[u] and graph[v] and can_reach(u, v, set()):
                return [u, v]
            graph[u].append(v)
            graph[v].append(u) #append in order so graphs traversed in order last edge only addd to set once seen

        return []
