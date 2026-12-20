class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        n = len(graph)
        colors = [0] * n  # 0:unvisited  1: group A   2: group B

        def dfs(node, group):
            colors[node] = group
            
            for nxt in graph[node]:
                if colors[nxt] == group:
                    return False
                if colors[nxt] == 0:
                    if not dfs(nxt, -group):
                        return False

            return True

        for i in range(n):
            if colors[i] == 0:
                if not dfs(i, 1):
                    return False

        return True

        