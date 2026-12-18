class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph = defaultdict(list)   # {0: [1]}
        for a, b in prerequisites:
            graph[b].append(a)

        path = [0] * numCourses   # 0: unvisited   1: visiting   2: visited
        # [0, 0]
        def dfs(c):
            if path[c] == 2:
                return True
            if path[c] == 1:
                return False

            path[c] = 1
            for nxt in graph[c]:
                if not dfs(nxt):
                    return False
            path[c] = 2

            return True

        for i in range(numCourses):
            if path[i] == 0:
                if not dfs(i):
                    return False

        return True


        
        