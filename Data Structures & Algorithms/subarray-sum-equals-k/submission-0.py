class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        #running subar
        #if doesnt equal k
        #curr sum-prev sum =k
        #hashmap store previous subarray 
        #curr_sum - k =prevsum
        # map prev_sum to counts
        #cant use two pointers and bc cant sort want contingous and cant account for negative which pointer even increment

        counter = 0
        seen = {0:1}
        running = 0
        for i in range(len(nums)):
            running+=nums[i]
          
            if (running -k) in seen:
              counter+=seen[(running-k)]
            
            if running in seen:
                seen[running] +=1
            else:
                seen[running] =1
        return counter
            