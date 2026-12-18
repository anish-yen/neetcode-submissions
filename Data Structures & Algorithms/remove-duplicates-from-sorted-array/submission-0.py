class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        
        if len(nums) == 1:
            return 1

        l,r =0,1

        while r<len(nums):

            while r<len(nums) and nums[r] == nums[l]:
                r+=1

            

            if r==len(nums):
                break

            l+=1
            nums[l] = nums[r]
            r+=1
        return l +1 #return number not index
        #2,10,30
            

