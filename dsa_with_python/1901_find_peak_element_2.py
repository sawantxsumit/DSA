'''
A peak element in a 2D grid is an element that is strictly greater than all of its adjacent neighbors to the left, right, top, and bottom.

Given a 0-indexed m x n matrix mat where no two adjacent cells are equal, find any peak element mat[i][j] and return the length 2 array [i,j].

You may assume that the entire matrix is surrounded by an outer perimeter with the value -1 in each cell.

You must write an algorithm that runs in O(m log(n)) or O(n log(m)) time.

Example :
Input: mat = [[1,4],[3,2]]
Output: [0,1]
Explanation: Both 3 and 4 are peak elements so [1,0] and [0,1] are both acceptable answers.
'''

class Solution(object):
    def findPeakGrid(self, mat):
        """
        :type mat: List[List[int]]
        :rtype: List[int]
        """
        m=len(mat)
        n=len(mat[0])
        low=0
        high=m-1
        
        while(low<=high):
            
            mid=(low+high)//2
            current=max(mat[mid])
            col=mat[mid].index(current)
            
            if mid>0:
                top=mat[mid-1][col]
            else:
                top=-1
            
            if mid<m-1:
                bottom=mat[mid+1][col]
            else:
                bottom=-1
                
            
            if current>top and current>bottom:
                return[mid,col]
            
            elif top>current:
                high=mid-1
            else:
                low=mid+1
                
a=Solution()
mat = [[1,4],[3,2]]
print(a.findPeakGrid(mat))            
                
            
            
        
