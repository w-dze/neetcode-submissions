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
            #check the leftmost cell
            #check the rightmost cell
            if board[i][0] == "O":
                dfs(i, 0)
            if board[i][len(board[i])-1] == "O":
                dfs(i, len(board[i])-1)

        for j in range(len(board[0])):
            #check the topmost cell
            #check the bottommost cell
            if board[0][j] == "O":
                dfs(0, j)
            if board[len(board)-1][j] == "O":
                dfs(len(board)-1, j)

        #after the loop finished
        #Y would indicate safe regions -> change it back to O
        #O would need to be changed to X
        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] == "Y":
                    board[i][j] = "O"
                elif board[i][j] == "O":
                    board[i][j]= "X"