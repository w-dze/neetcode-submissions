import heapq
from collections import deque, Counter
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        dq = deque()
        frequency = Counter(tasks)
        time = 0
        heap = []
        
        for key, value in frequency.items():
            heap.append(-value)
        
        heapq.heapify(heap)

        while heap or dq:
            time +=1

            #release tasks whose cooldown has finished
            if dq and dq[0][1] == time:
                #we want to get rid starting at the front
                recent, available_time = dq.popleft()
                heapq.heappush(heap,recent)

            #execute the most frequent available task
            if heap:
                recent = heapq.heappop(heap)
                #because everything is negated
                recent += 1
                # put the task into cooldown if unfinished
                if recent < 0:
                    available_time = time + n + 1
                    dq.append((recent, available_time))
        
        return time