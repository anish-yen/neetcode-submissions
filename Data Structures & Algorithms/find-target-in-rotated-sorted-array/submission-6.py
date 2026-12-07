class Solution:
    def search(self, nums: List[int], target: int) -> int:
        

        #if mid. <r right same half, else diff half
        # if mid<r- sorted half

        l, r = 0, len(nums)-1

        while l<=r:
            mid = (l+r)//2

            if nums[mid] == target:
                return mid
            
            if nums[mid] <= nums[r]: #sorted half
                if nums[mid] < target <=nums[r]: #check based on right side because moving that ptr forward
                    l = mid+1
                else:
                    r= mid-1
            else:
                if nums[l] <= target< nums[mid]:
                    r= mid-1
                else:
                    l =mid+1
        return -1
        
