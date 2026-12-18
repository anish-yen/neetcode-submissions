class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        
        #use placeholder from back, and put larger in in last open Solution
        #sorted arrays pokus space at end, 

        p1 = m - 1          # Last valid element in nums1
        p2 = n - 1          # Last element in nums2
        p_merge = m + n - 1 # Last slot in nums1

        while p2 >= 0:
            #print(p1, nums1)
            if p1 >= 0 and nums1[p1] > nums2[p2]:
                nums1[p_merge] = nums1[p1]
                p1 -= 1
            else:
                nums1[p_merge] = nums2[p2]
                p2 -= 1
            p_merge -= 1