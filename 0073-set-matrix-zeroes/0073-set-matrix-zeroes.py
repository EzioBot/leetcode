class Solution(object):
    def setZeroes(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None
        """

        zero_positions = []

        # First traversal: Find original zeros
        for row in range(len(matrix)):
            for col in range(len(matrix[0])):
                if matrix[row][col] == 0:
                    zero_positions.append((row, col))

        # Second traversal: Set rows and columns to zero
        for row, col in zero_positions:

            # Make the entire column zero
            for i in range(len(matrix)):
                matrix[i][col] = 0

            # Make the entire row zero
            for i in range(len(matrix[0])):
                matrix[row][i] = 0