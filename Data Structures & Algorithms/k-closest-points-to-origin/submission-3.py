import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # we could use a max heap
        # make sure the max heap size stays at exactly k
        # we pop the largest one whenever a smaller distance comes in
        # this way we would only have smallest two distance
        result = []
        heap = []

        for x, y in points:
            distance = x*x + y*y
            if len(heap) < k:
                heapq.heappush(heap,(-distance, x, y))
            elif distance < -heap[0][0]:
                heapq.heappop(heap)
                heapq.heappush(heap,(-distance, x, y))
        
        for distance, x, y in heap:
            result.append([x,y])
        
        return result

