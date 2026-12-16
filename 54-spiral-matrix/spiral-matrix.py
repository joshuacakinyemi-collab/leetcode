class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:

        up, down = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        col = 0
        row = 0
        point = 'right'
        arr = []
        for i in range(len(matrix) * len(matrix[0])):
            arr.append(matrix[row][col])

            if point == 'right' and col == right:
                point = 'down'
                up += 1
            elif point == 'down' and row == down:
                point = 'left'
                right -= 1
            elif point == 'left' and col == left:
                point = 'up'
                down -= 1
            elif point == 'up' and row == 0 + up:
                point = 'right'
                left += 1

            if point == 'right':
                col += 1
            elif point == 'down':
                row += 1
            elif point == 'left':
                col -= 1
            elif point == 'up':
                row -= 1

        return arr

                




        