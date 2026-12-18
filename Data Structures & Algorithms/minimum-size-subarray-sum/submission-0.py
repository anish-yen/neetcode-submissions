class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        
        #keep shrinking less than target

        best = float("inf") # if none exists

        l =0 

        #one at a time
        currsum = 0

        for r in range(len(nums)): #move r one at time
            currsum+=nums[r]
            
            #might need to shrink multiple times
            while currsum>= target:
                best = min(best, (r-l+1))
                currsum-=nums[l]
                l+=1


        if best == float("inf"):
            return 0
        else:
            return best
