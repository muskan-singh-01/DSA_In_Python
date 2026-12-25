from collections import Counter, deque
import heapq

class Solution:
    def leastInterval(self, tasks, n) :

        freq = Counter(tasks)

        # Max Heap (negative frequencies)
        heap = [-count for count in freq.values()]
        heapq.heapify(heap)

        # Queue: [remaining_frequency, available_time]
        q = deque()

        time = 0

        while heap or q:

            time += 1

            if heap:
                count = 1 + heapq.heappop(heap)

                if count < 0:
                    q.append((count, time + n))

            if q and q[0][1] == time:
                heapq.heappush(heap, q.popleft()[0])

        return time