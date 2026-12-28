class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0

        def dfs (row, col):
            if row < 0 or row >= len(grid) or col < 0 or col >= len(grid[row]) or grid[row][col] == "0":
                return
            else:
                grid[row][col] = "0"
                dfs(row-1, col)
                dfs(row, col-1)
                dfs(row+1, col)
                dfs(row, col+1)
            
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "0":
                    continue
                else:
                    # when grid[i][j] = 1
                    # perform dfs
                    count += 1
                    dfs(i,j)
        
        return count
