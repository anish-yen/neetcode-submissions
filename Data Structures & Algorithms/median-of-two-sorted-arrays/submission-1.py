class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        
        #partition is valid l1<r2 

        #if l1>r2 - hi mid-1 a took too many on left side

        ##if l2>r1 - lo mid+1 a didnt take enough on left side

        A, B = nums1, nums2
        if len(A)>len(B):
            A,B = B,A
        
        total = len(A) + len(B)
        half = total //2 #right is one more than left floor division rounds down

        l,r = 0, len(A) -1 #binary search other cut in range

        #cutb = half-(cuta+1) #nums took always one more than cut index
        #balance the four parts

        while True:
            cuta = (l+r) //2
            cutb = half-(cuta+1) -1 #index -1 bc 0 index vs num elembets
            if cuta>=0:
                l1 = A[cuta] #if empty edge cases
            else:
                l1= float("-inf")
            
            if cuta+1 < len(A):
                r1 = A[cuta+1]
            else:
                r1 = float("inf")
            
            if cutb>=0:
                l2 = B[cutb]
            else:
                l2= float("-inf")
            
            if cutb+1 < len(B): #check bounds want to make sure the partitions still exist
            #ghost number never mess up order
                r2 = B[cutb+1]
            else:
                r2 = float("inf") 

                #compare partition vals
            
            if l1> r2:
                r = cuta-1
            elif l2>r1:
                l = cuta+1
            else:
                left = max(l1,l2)
                right = min (r1,r2)

                #odd
                if total%2==1:
                    ans = right
                    
                #even
                else: 
                    
                    ans = (left+right) /2
                return ans