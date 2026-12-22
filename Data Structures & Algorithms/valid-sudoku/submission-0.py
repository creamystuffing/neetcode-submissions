class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = {i: set() for i in range(9)}
        cols = {i: set() for i in range(9)}
        boxes = {(r, c): set() for r in range(3) for c in range(3)}

        for r in range(9):
            for c in range(9):

                num = board[r][c]
                if num == ".":
                    continue

                if num in rows[r] or num in cols[c] or num in boxes[r//3,c//3]:
                    return False
                else:
                    rows[r].add(num)
                    cols[c].add(num)
                    boxes[r//3,c//3].add(num)
        
        return True