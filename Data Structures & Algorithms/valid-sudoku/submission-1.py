class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        #sets 1 per row, 1 per col, 1 per box
        #(r//3 *3 ) + (c//3)

        rows = []
        cols = []
        boxes = []
        for i in range(9):
            rows.append(set())
            cols.append(set())
            boxes.append(set())
        
        for r in range(9):
            for c in range(9):
                d = board[r][c]
                if d == ".":
                    continue
                box = (r//3 ) *3  + (c//3)

                if d in rows[r] or d in cols[c] or d in boxes[box]:
                    return False
                rows[r].add(d)
                cols[c].add(d)
                boxes[box].add(d)
        return True