class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        if not matrix:
            return False
        
        
        #range of row then search that row

        #row search

        l,r =0, len(matrix)-1
        row = 0

        while l<=r:

            mid = (l+r)//2

            if target> matrix[mid][-1]:
                l = mid+1
            elif target<= matrix[mid][0]:
                r = mid-1
            else:
                row = mid
                break
        

        #col search


        l,r =0, len(matrix[row])-1
        col = 0

        while l<=r:

            mid = (l+r)//2
            #val = matrix[row][mid]

            if target> matrix[row][mid]:
                l = mid+1
            elif target< matrix[row][mid]:
                r = mid-1
            else:
                return True
        return False