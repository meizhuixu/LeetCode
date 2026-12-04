class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        task_freq = Counter(tasks)
        pq = []
        for _, freq in task_freq.items():
            heapq.heappush(pq, -freq)

        queue = deque()
        time = 0
        while queue or pq:
            if not pq and queue:
                time = queue[0][0]
            else:
                time += 1

            if pq:
                neg_freq = heapq.heappop(pq)
                neg_freq += 1
                if neg_freq < 0:
                    queue.append((time + n, neg_freq))

            if queue and queue[0][0] == time:
                _, neg_freq = queue.popleft()
                heapq.heappush(pq, neg_freq)

        return time
            



        