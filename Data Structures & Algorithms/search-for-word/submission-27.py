class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        visited = set()

        def backtrack(r, c, i):
            if i >= len(word):
                return True

            if (
                r < 0 or r >= ROWS or
                c < 0 or c >= COLS or
                (r, c) in visited or
                board[r][c] != word[i]
            ):
                return False
            
            visited.add((r, c))
            a = backtrack(r + 1, c, i + 1)
            b = backtrack(r, c + 1, i + 1)
            e = backtrack(r - 1, c, i + 1)
            d = backtrack(r, c - 1, i + 1)
            visited.remove((r, c))

            return any([a, b, e, d])
        
        for r in range(len(board)):
            for c in range(len(board[0])):
                if backtrack(r, c, 0):
                    return True
        
        return False
