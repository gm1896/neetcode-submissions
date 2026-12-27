class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        low, high = 0, m*n - 1

        while low <= high: 
            mid = (low+high) // 2
            row = mid // n
            col = mid % n

            matrix_element = matrix[row][col]

            if target > matrix_element: 
                low = mid + 1
            elif target < matrix_element:
                high = mid - 1
            else: 
                return True
        return False
