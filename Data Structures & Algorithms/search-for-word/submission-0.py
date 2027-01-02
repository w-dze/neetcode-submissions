class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        #use dfs
        #start with searching for the first letter in the word

        #keep track of the visited
        visited = set()
        
        def dfs(row, col, i):
            if i == len(word):
                return True

            if row < 0 or row >= len(board) or col < 0 or col >= len(board[row]):
                return False

            if (row, col) in visited:
                return False
            
            if board[row][col] == word[i]:
                visited.add((row, col))
                
            else:
                return False
            
            found = dfs(row-1, col, i+1) or dfs(row+1, col, i+1) or dfs(row, col - 1, i+1) or dfs(row, col + 1, i+1)

            visited.remove((row, col))
            return found 
        
        for i in range(len(board)):
            for j in range(len(board[i])):
                if dfs(i, j, 0):
                    return True
        return False

            