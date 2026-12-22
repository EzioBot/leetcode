class Solution(object):
    def uniquePaths(self, m, n):
        """
        :type m: int
        :type n: int
        :rtype: int
        """
        # top down  DP [memoization]
        # Time: O(m*n)
        # Space: O(m*n)
        # m is length, n is height 
        memo = {(0,0):1}
        
        def path(i,j): 
            if (i,j) in memo: 
                return memo[(i,j)] 
            elif i < 0 or j < 0 or i == m or j == n: 
                return 0 
            else: 
                val = path(i, j-1) + path(i-1, j) 
                memo[(i,j)] = val 
                return val 

                # (i-1) for top side recursion 
                # (j-1) for left side recursion   
        return path(m-1, n-1) 
        # bottom right recursion 