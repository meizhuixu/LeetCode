class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        n = len(graph)
        self.paths = []

        def dfs(i, path):
            if i == n - 1:
                self.paths.append(path[:])
                return

            for nxt in graph[i]:
                path.append(nxt)
                dfs(nxt, path)
                path.pop()

        dfs(0, [0])
        return self.paths

            

        