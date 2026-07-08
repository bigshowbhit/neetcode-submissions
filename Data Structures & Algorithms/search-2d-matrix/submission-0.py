class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rowsCount = len(matrix)
        colCount = len(matrix[0])

        topRow = 0
        bottomRow = rowsCount - 1

        while topRow<=bottomRow:
            midRow = (topRow + bottomRow) // 2

            if target > matrix[midRow][-1]:
                topRow = midRow + 1
            elif target < matrix[midRow][0]:
                bottomRow = midRow - 1
            else:
                break
        if not topRow<=bottomRow:
            return False
        
        left, right = 0, colCount - 1
        midRow = (topRow+bottomRow) // 2
        while left<=right:
            m = (left+right) // 2
            if target > matrix[midRow][m]:
                left = m+1
            elif target<matrix[midRow][m]:
                right = m-1
            else:
                return True
        return False
        