import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap =[]
        #import distance into heap
        #one pass- populate with k heap, size k-heap use max heap push negative
        #k closest points# push tuple, distance heap
        for i in range(len(points)):
            x= points[i][0]
            y= points[i][1]
            distance = math.sqrt(x**2 + y**2)
            if len(heap) <k:
                heapq.heappush(heap, (-distance, x, y))
            elif distance < -heap[0][0]: # reconvert for comparisons
                heapq.heapreplace(heap, (-distance, x,y))
        res= []
        for _, x,y in heap:
            res.append([x,y])
        return res
