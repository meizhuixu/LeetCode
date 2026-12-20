class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        n = len(graph)
        colors = [0] * n  # 0:unvisited  1: group A   2: group B

        def dfs(node, group):
            if colors[node] == group:
                return True
            if colors[node] == -group:
                return False
            
            colors[node] = group
            for nxt in graph[node]:
                if not dfs(nxt, -group):
                    return False
            return True

        for i in range(n):
            if colors[i] == 0:
                if not dfs(i, 1):
                    return False

        return True

        