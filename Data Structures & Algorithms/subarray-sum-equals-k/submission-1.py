class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        #running subar
        #if doesnt equal k
        #curr sum-prev sum =k
        #hashmap store previous subarray 
        #curr_sum - k =prevsum # numbers in between add to k bc diff = k 
        # add all such starts
        # map prev_sum to counts
        #cant use two pointers and bc cant sort want contingous and cant account for negative which pointer even increment

        #prefix sum/freq - all : subtract everythign before- 

        #When you see…	Think…
#“What’s the sum between these two indices?” repeated for different ranges	Prefix sums. Subtract the total before the range from the total through its end.
#“How many contiguous ranges add up to exactly k?”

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
            