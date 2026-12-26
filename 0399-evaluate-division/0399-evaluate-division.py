class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        # build undirected graph
        graph = defaultdict(list)
        n = len(equations)
        for i in range(n):
            a, b = equations[i]
            graph[a].append((b, values[i]))
            graph[b].append((a, 1 / values[i]))

        results = []
        def dfs(a, b, value):
            if a == b:
                return value

            visited.add(a)
            res = -1
            for nxt, v in graph[a]:
                if nxt not in visited:
                    res = dfs(nxt, b, value * v)
                    if res != -1:
                        return res

            return res

        for c, d in queries:
            if c not in graph or d not in graph:
                results.append(-1.0)
            else:
                visited = set()
                res = dfs(c, d, 1)
                results.append(res)

        return results