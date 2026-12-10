import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap =[]
        #kth largest- use min heap len k, if element larger than the min of that heap- replace element with that
        #index k at end return
        for i in range(len(nums)):
            if len(heap) < k:
                heapq.heappush(heap, nums[i])
            else:
                if nums[i]> heap[0]:
                    heapq.heappop(heap)
                    heapq.heappush(heap, nums[i])
        return heap[0]


