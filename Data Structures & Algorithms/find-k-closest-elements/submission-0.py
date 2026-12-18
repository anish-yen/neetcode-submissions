class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        
        #abs 
        #break a tie with left value
        #binary search
        #res arry- keep going, 
        #return window

        #find insertion point

        #left of that spot vs at that spot


        # Binary search to find insertion point of x
        l, r = 0, len(arr)

        while l < r:
            mid = (l + r) // 2

            if arr[mid] < x:
                l = mid + 1
            else:
                r = mid

        # Start pointers on either side of insertion point
        l = l - 1

        # Expand window k times
        for i in range(k):

            if l < 0:
                r += 1

            elif r >= len(arr):
                l -= 1

            elif abs(arr[l] - x) <= abs(arr[r] - x):
                l -= 1

            else:
                r += 1

        # Return selected window in sorted order
        return arr[l + 1:r]