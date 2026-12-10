import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap =[]
        #max heaps- repeated taking largest thing store negatives

        #one pass to push in as negatives

        #keep going until fewer than 2 stone remain

        for stone in stones:
            heapq.heappush(heap, -stone)
        

        while len(heap)>= 2:
            first  = -heapq.heappop(heap)
            second  = -heapq.heappop(heap)
            if first -second!=0: #both stones destroyed
                heapq.heappush(heap, -(first-second))
        if heap:
            return -heapq.heappop(heap)
        else:
            return 0