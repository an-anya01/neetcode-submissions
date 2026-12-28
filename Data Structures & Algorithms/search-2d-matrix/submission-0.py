class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        i,j,ii,jj=0,0,len(matrix)-1,len(matrix[0])-1
        
        for l in range(len(matrix)):
            if matrix[l][0]<=target and matrix[l][len(matrix[0])-1]>=target:
                i=l
        l=0
        r=len(matrix[0])-1
        while(l<=r):
            mid=l+((r-l)//2)
            if matrix[i][mid]==target:
                return True
            elif matrix[i][mid]>target:
                r=mid-1
            else:
                l=mid+1
        return False
        
        