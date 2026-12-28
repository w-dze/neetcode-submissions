from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque()
        fresh = 0
        minutes = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    # we count the number of fresh fruits
                    fresh +=1
                elif grid[i][j] == 2:
                    # we add the rotten fruit's coordinates to the queue
                    queue.append((i,j))
        
        while queue and fresh > 0:
            for _ in range(len(queue)):
                i, j = queue.popleft()
                if i - 1 >= 0 and grid[i-1][j] == 1:
                    grid[i-1][j] = 2
                    fresh -=1
                    queue.append((i-1, j))
                if i+1 < len(grid) and grid[i+1][j] == 1:
                    grid[i+1][j] = 2
                    fresh -=1
                    queue.append((i+1, j))
                if j - 1 >= 0 and grid[i][j-1] == 1:
                    grid[i][j-1] = 2
                    fresh -=1
                    queue.append((i, j-1))
                if j + 1 < len(grid[i]) and grid[i][j+1] == 1:
                    grid[i][j+1] = 2
                    fresh -=1
                    queue.append((i, j+1))
            minutes +=1
        
        if fresh > 0:
            return -1
        else:
            return minutes
