class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        

        res = []
        nums.sort()
        
        for i in range(len(nums)-2): # pick first number
            l,r = i+1, len(nums)-1 #for l,r ptrs
            #dont forget skip dupe starting vals as well
            if i> 0 and nums[i] == nums[i-1]:
                continue

            while l<r: #so its to check all pairs if theres multiple pairs for same i

                while l<r and nums[l] + nums[r] >  -nums[i]: #pick other two numbers
                    r-=1
                while l <r and nums[l] + nums[r] < -nums[i]:
                    l+=1
                            
                if l<r and nums[l] + nums[r] ==  -nums[i]:
                    res.append([nums[l], nums[r], nums[i]])
                    l+=1
                    r-=1
                    while l<r and nums[l] ==nums[l-1]:
                        l+=1
                    while l<r and nums[r] ==nums[r+1]:
                        r-=1    
                    #skip dupes here based on pointers etc
        return res       
