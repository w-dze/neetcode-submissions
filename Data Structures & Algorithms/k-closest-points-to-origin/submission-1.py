import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        #i would want to keep a min heap
        #i would just keep (distance, index) 
        result = []
        heap = []

        for i in range(len(points)):
            x = points[i][0]
            y = points[i][1]
            distance = x*x + y*y
            heap.append((distance, i))

        heapq.heapify(heap)

        for i in range(k):
            distance, index = heapq.heappop(heap)
            result.append(points[index])

        return result        