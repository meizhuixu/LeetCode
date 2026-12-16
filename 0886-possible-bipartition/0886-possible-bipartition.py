class Solution:
    def possibleBipartition(self, n: int, dislikes: list[list[int]]) -> bool:
        graph = [[] for i in range(n + 1)]
        for a, b in dislikes:
            graph[a].append(b)
            graph[b].append(a)

        groups = [0] * (n + 1)

        def dfs(person, state):
            groups[person] = state
            for dislike in graph[person]:
                if groups[dislike] == state:
                    return False
                if groups[dislike] == 0:
                    if not dfs(dislike, -state):
                        return False

            return True

        for i in range(1, n + 1):
            if groups[i] == 0:
                if not dfs(i, 1):
                    return False

        return True

        