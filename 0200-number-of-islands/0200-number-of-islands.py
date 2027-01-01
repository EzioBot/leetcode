class Solution(object):
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        rows = len(grid) 
        cols = len(grid[0])

        def dfs(i, j): 
            if i < 0 or i>= rows or j < 0 or j >= cols or grid[i][j] != '1': 
                return 
            else: 
                grid[i][j] = '0'
                dfs(i, j+1) # go to right
                dfs(i+1, j) # go to bottom 
                dfs(i, j-1) # go to left 
                dfs(i-1, j) # go to up 

        num_islands = 0 
        for row in range(rows): 
            for col in range(cols): 
                if grid[row][col] == '1': 
                    num_islands += 1 
                    dfs(row, col)
            
        return num_islands 

        # Time:  O(m*n) 
        # Space: O(m*n)