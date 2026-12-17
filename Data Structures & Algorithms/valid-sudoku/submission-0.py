class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            for j in range(9):
                for k in range(i+1,9):
                    if board[i][j]!='.' and board[i][j]==board[k][j]:
                        return False
                for k in range(j+1,9):
                    if board[i][j]!='.' and board[i][j]==board[i][k]:
                        return False
        for i in range(0,9,3):
            for j in range(0,9,3):
                s=set()
                for k in range(i,i+3):
                    for l in range(j,j+3):
                        if board[k][l]!='.' and board[k][l] in s:
                            return False
                        s.add(board[k][l])
        return True
