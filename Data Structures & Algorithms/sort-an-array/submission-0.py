class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        #split array in half urecursive
        #merge seems too long will try quicksort
        
        # def quicksort()

        #basecase-> len of subarray =1
        #compare front elemnet of two haves 
        #each half take current front elemnet
        #sort in ascending order
        #if one half runs out append rest 

        def merge(arr1, arr2):
            l,r = 0,0

            res=[]
            while l<len(arr1) and r<len(arr2):
                if arr1[l] < arr2[r]:
                    res.append(arr1[l])
                    l+=1
                else:
                    res.append(arr2[r])
                    r+=1
            while l<len(arr1):
                res.append(arr1[l])
                l+=1
            while r<len(arr2):
                res.append(arr2[r])
                r+=1
        
            return res
        
        def merge_sort(arr):
            if len(arr)<=1:
                return arr
            
            mid = len(arr)//2

            arr1 = arr[:mid]
            arr2 = arr[mid:]

            return merge(merge_sort(arr1), merge_sort(arr2))
        return merge_sort(nums)


        






