from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        counts = Counter(nums)
        buckets = []
        #initalize freq buckets

        for i in range(len(nums) +1):
            buckets.append([])

       # print(buckets )
        
        for num in counts:
            buckets[counts[num]].append(num)
        
      #  print(buckets )

        #reverse order

        res = []

        for i in range(len(buckets)-1, 0, -1):
            for num in buckets[i]: #nested loop
                res.append(num)
                if len(res) ==k: #check len res
                    return res
