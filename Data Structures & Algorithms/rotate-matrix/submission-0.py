class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        l, r = 0, len(matrix) - 1
        while l < r:
            # The for loop run len(matrix) - 1 times for the top row
            for i in range(r-l):
                top, bottom = l, r

                # Saving the topLeft
                topLeft = matrix[top][l+i]

                # Moving bottom left to top left 
                matrix[top][l+i] = matrix[bottom-i][l]

                # Moving bottom right to bottom left 
                matrix[bottom-i][l] = matrix[bottom][r-i]
                
                # Moving top right to bottom right 
                matrix[bottom][r-i] = matrix[top+i][r]
                
                # Moving the top left to top right 
                matrix[top+i][r] = topLeft
            r -= 1 
            l += 1
