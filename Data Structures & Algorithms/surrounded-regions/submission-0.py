class Solution:
    def solve(self, board: List[List[str]]) -> None:
        def dfs(row, col):
            if row < 0 or row >= len(board) or col < 0 or col >= len(board[0]) or board[row][col] != "O":
                return
            board[row][col] = "Y"
            dfs(row-1, col)
            dfs(row+1, col)
            dfs(row, col+1)
            dfs(row, col-1)

        #then traverse only the O's on the border
        for i in range(len(board)):
            for j in range(len(board[i])):
                if (i==0 or i == len(board)-1 or j==0 or j==len(board[0])-1) and board[i][j] == "O":
                    dfs(i, j)
        #after the loop finished
        #Y would indicate safe regions -> change it back to O
        #O would need to be changed to X
        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] == "Y":
                    board[i][j] = "O"
                elif board[i][j] == "O":
                    board[i][j]= "X"