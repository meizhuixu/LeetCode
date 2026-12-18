class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        # cycle: return []
        # no cycle: return path

        graph = defaultdict(list)   # {0: [1, 2], 1: [3], 2: [3]}
        for a, b in prerequisites:
            graph[b].append(a)

        path = [0] * numCourses # 0: unvisited   1: visiting    2: visited
        # [2, 2, 2, 2]
        res = []  # [3, 1, 2, 0]

        def dfs(c):
            if path[c] == 1:
                return False
            if path[c] == 2:
                return True

            path[c] = 1
            for nxt in graph[c]:
                if not dfs(nxt):
                    return False
            path[c] = 2
            res.append(c)

            return True

        for i in range(numCourses):
            if path[i] == 0:
                if not dfs(i):
                    return []

        return res[::-1]