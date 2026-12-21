class Solution:
    def possibleBipartition(self, n: int, dislikes: list[list[int]]) -> bool:
        # build undirected graph
        graph = defaultdict(list)
        for a, b in dislikes:
            graph[a].append(b)
            graph[b].append(a)

        colors = [0] * (n + 1) # 0: unvisited  1: first group a   -1: second group
        def dfs(p, color):
            colors[p] = color

            for nxt in graph[p]:
                if colors[nxt] == color:
                    return False
                if colors[nxt] == 0:
                    if not dfs(nxt, -color):
                        return False

            return True

        for i in range(1, n + 1):
            if colors[i] == 0:
                if not dfs(i, 1):
                    return False

        return True

        