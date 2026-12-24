class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        rows = len(matrix) 
        cols = len(matrix[0])
        for row in range(rows):
            for col in range(cols): 
                if matrix[row][col] == target: 
                    return True 
        return False 