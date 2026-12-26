class Solution:
    def possibleBipartition(self, n: int, dislikes: list[list[int]]) -> bool:
        # 1. build undirected graph
        # time O(E)   space  O(E+V)
        graph = defaultdict(list)
        for a, b in dislikes:
            graph[a].append(b)
            graph[b].append(a)

        # 2. dfs
        # 0: unvisited   1: group1    -1: group2
        # time O(E+V)  space O(V)
        colors = [0] * (n + 1)
        def dfs(p, group):
            colors[p] = group

            for nxt in graph[p]:
                if colors[nxt] == group:
                    return False
                if colors[nxt] == 0:
                    if not dfs(nxt, -group):
                        return False

            return True

        for i in range(1, n + 1):
            if colors[i] == 0:
                if not dfs(i, 1):
                    return False

        return True