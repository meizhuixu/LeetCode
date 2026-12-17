class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        graph = defaultdict(list)
        in_degree = [0] * numCourses
        for a, b in prerequisites:
            graph[b].append(a)
            in_degree[a] += 1

        queue = deque()
        for i, num in enumerate(in_degree):
            if num == 0:
                queue.append(i)

        res = []
        while queue:
            curr = queue.popleft()
            res.append(curr)

            for nxt in graph[curr]:
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    queue.append(nxt)

        return res if len(res) == numCourses else []