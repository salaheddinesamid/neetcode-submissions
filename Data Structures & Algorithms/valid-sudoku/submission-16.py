class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        ## Validate each row:
        for row in board:
            seen = set()
            for col in row:
                if col == ".":
                    continue
                if col in seen:
                    return False
                seen.add(col)

        ## Validate each column
        for j in range(len(board[0])):
            seen = set()
            for i in range(len(board)):
                if board[i][j] == ".":
                    continue
                if board[i][j] in seen:
                    return False
                seen.add(board[i][j])

        # Validate each box
        for box_row in range(0, 9 , 3):
            for box_col in range(0, 9, 3):
                seen = set()
                for row in range(box_row, box_row + 3):
                    for col in range(box_col, box_col + 3):
                        if board[row][col] == ".":
                            continue
                        
                        if board[row][col] in seen:
                            return False
                        seen.add(board[row][col])

        return True
