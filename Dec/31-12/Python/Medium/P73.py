class Solution(object):
    def setZeroes(self, matrix):
        rows = len(matrix)
        cols = len(matrix[0])

        zeroInFirstCol = False

        # Step 1: Mark rows and columns
        for row in range(rows):
            if matrix[row][0] == 0:
                zeroInFirstCol = True

            for col in range(1, cols):
                if matrix[row][col] == 0:
                    matrix[row][0] = 0
                    matrix[0][col] = 0

        # Step 2: Set zeroes (traverse backwards)
        for row in range(rows - 1, -1, -1):
            for col in range(cols - 1, 0, -1):
                if matrix[row][0] == 0 or matrix[0][col] == 0:
                    matrix[row][col] = 0

            if zeroInFirstCol:
                matrix[row][0] = 0