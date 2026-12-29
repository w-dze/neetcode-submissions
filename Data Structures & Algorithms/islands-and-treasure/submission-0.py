from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        queue = deque()

        #we start by finding the treasure
        #and then find if there are land surronding it

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    queue.append((i,j))
        
        while queue:
            i, j = queue.popleft()
            if i - 1 >= 0 and grid[i-1][j] == 2147483647:
                grid[i-1][j] = grid[i][j] + 1
                queue.append((i-1,j))
            if i + 1 < len(grid) and grid[i+1][j] == 2147483647:
                grid[i+1][j] = grid[i][j] + 1
                queue.append((i+1, j))
            if j - 1 >= 0 and grid[i][j-1] == 2147483647:
                grid[i][j-1] = grid[i][j] + 1
                queue.append((i, j-1))
            if j + 1 < len(grid[i]) and grid[i][j+1] == 2147483647:
                grid[i][j+1] = grid[i][j]+1
                queue.append((i, j+1))
