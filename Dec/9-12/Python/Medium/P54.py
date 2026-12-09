class Solution:
    def spiralOrder(self, matrix):
        if not matrix or not matrix[0]:
            return []

        top = 0
        bottom = len(matrix) - 1
        left = 0
        right = len(matrix[0]) - 1

        spiral = []

        while top <= bottom and left <= right:

            # Left to right
            for i in range(left, right + 1):
                spiral.append(matrix[top][i])
            top += 1

            # Top to bottom
            for i in range(top, bottom + 1):
                spiral.append(matrix[i][right])
            right -= 1

            # Right to left
            if top <= bottom:
                for i in range(right, left - 1, -1):
                    spiral.append(matrix[bottom][i])
                bottom -= 1

            # Bottom to top
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    spiral.append(matrix[i][left])
                left += 1

        return spiral