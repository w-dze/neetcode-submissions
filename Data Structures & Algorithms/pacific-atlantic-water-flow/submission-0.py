class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # we want cells that flow into both ocean
        pacific = set()
        atlantic = set()

        def dfs(row, col, visited, prev):
            if row < 0 or row >= len(heights) or col < 0 or col >= len(heights[0]):
                return
            if heights[row][col] < prev:
                return
            if (row, col) in visited:
                return
            
            visited.add((row,col))

            dfs(row-1, col, visited, heights[row][col])
            dfs(row+1, col, visited, heights[row][col])
            dfs(row, col-1, visited, heights[row][col])
            dfs(row, col+1, visited, heights[row][col])

        #left and right borders
        for i in range(len(heights)):
            dfs(i, 0, pacific, 0)
            dfs(i, len(heights[i])-1, atlantic, 0)

        #up and down borders
        for j in range(len(heights[0])):
            dfs(0, j, pacific, 0)
            dfs(len(heights)-1, j, atlantic, 0)

        result = []
        for (i, j) in pacific & atlantic:
            result.append([i,j])

        return result            