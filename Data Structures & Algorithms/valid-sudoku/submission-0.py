class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # check rows
        for row in board:
            seen = set()
            for cell in row:
                if(cell!="."):
                    if(cell not in seen):
                        seen.add(cell)
                    else:
                        return False

        # check columns
        for col in range(9):
            seen = set()
            for row in range(9):
                if(board[row][col]!="."):
                    if(board[row][col] not in seen):
                        seen.add(board[row][col])
                    else:
                        return False

        # check 3x3 box

        my_list1 = [0,3,6]
        my_list2 = [0,3,6]

        for box_row in my_list1:
            for box_col in my_list2:
                seen = set()
                for i in range(box_row, box_row + 3):
                    for j in range(box_col, box_col+3):
                        if(board[i][j]!="."):
                            if(board[i][j] not in seen):
                                seen.add(board[i][j])
                            else:
                                return False
                                
        return True



        