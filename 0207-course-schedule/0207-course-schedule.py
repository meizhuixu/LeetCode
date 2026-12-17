class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph = defaultdict(list)
        in_degree = [0] * numCourses
        for a, b in prerequisites:
            graph[b].append(a)
            in_degree[a] += 1

        queue = deque()
        for i, num in enumerate(in_degree):
            if num == 0:
                queue.append(i)

        count = 0
        while queue:
            curr = queue.popleft()
            count += 1

            for nxt in graph[curr]:
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    queue.append(nxt)

        return True if count == numCourses else False

        
