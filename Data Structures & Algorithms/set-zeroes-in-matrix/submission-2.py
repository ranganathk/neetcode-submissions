class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        ROWS, COLS = len(matrix), len(matrix[0])

        def markRowAndColumn(R, C):
            for r in range(0, ROWS):
                if (matrix[r][C] != 0):
                    matrix[r][C] = float("-inf")
            
            for c in range(0, COLS):
                if (matrix[R][c] != 0):
                    matrix[R][c] = float("-inf")

        for r in range(0, ROWS):
            for c in range(0, COLS):
                if (matrix[r][c] == 0):
                    markRowAndColumn(r, c)
        
        for r in range(0, ROWS):
            for c in range(0, COLS):
                if (matrix[r][c] == float("-inf")):
                    matrix[r][c] = 0

        
