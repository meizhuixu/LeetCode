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
            for nxt, v in graph[a]:
                if nxt not in visited:
                    res = dfs(nxt, b, value * v)
                    if res is not None:
                        return res

            return None

        for c, d in queries:
            if c not in graph or d not in graph:
                results.append(-1.0)
            else:
                visited = set()
                res = dfs(c, d, 1)
                if res:
                    results.append(res)
                else:
                    results.append(-1.0)

        return results

            


            


        