class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        
        #binary search on smaller array
        #find split everything left less than everything tight
        #middle = ((m+n+1)//2) 

        A, B = nums1, nums2
        if len(A) > len(B):
            A, B = B, A

        total = len(A) + len(B)
        half = total // 2
        lo, hi = 0, len(A) - 1

        while True:
            i = (lo + hi) // 2 #last index on left side of A
            j = half - i - 2  # (i + 1) + (j + 1) = half

            if i >= 0: #last on left side
                a_left = A[i]
            else:
                a_left = float("-inf")

            if i + 1 < len(A): #first on right side
                a_right = A[i + 1]
            else:
                a_right = float("inf")

            if j >= 0:
                b_left = B[j]
            else:
                b_left = float("-inf")

            if j + 1 < len(B):
                b_right = B[j + 1]
            else:
                b_right = float("inf")

            if a_left > b_right:
                hi = i - 1
            elif b_left > a_right:
                lo = i + 1
            else:
                right_min = min(a_right, b_right)
                if total % 2:
                    return right_min #max of left side + least of right side = median
                return (max(a_left, b_left) + right_min) / 2