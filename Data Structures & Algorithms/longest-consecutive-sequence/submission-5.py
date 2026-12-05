class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #seen = set(nums)
        #use a set to see if lower num in seen
        #running best value
        vals = set(nums) # need a set for unique values 

        best = 0
        for num in nums:
            currlen = 1
            if num-1 in vals:  #check if already checked sequences (n-1) -1
                continue
            while num+1 in vals: #see how long sequence can go +!
                currlen+=1
                num +=1
            best= max(currlen, best)
        return best
                #set to see all nums
               
        # if not, keep going see largest- currlen, add one every time
        # compare best and currlen to find and return best if its consecturive
