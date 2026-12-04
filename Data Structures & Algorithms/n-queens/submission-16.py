class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [["." for i in range(n)] for i in range(n)]
        cols, diag, antidiag = set(), set(), set()
        res = []
        
        def dfs(r, board):
            if r >= n:
                res.append(["".join(item) for item in board])
                return
            
            for c in range(n):

                if c in cols or (r + c) in diag or (r - c) in antidiag:
                    continue

                board[r][c] = "Q"
                cols.add(c)
                diag.add(r + c)
                antidiag.add(r - c)
                dfs(r + 1, board)
                cols.remove(c)
                diag.remove(r + c)
                antidiag.remove(r - c)
                board[r][c] = "."
            
        dfs(0, board)

        return res

                
                

