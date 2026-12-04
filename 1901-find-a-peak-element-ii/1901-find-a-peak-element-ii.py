
class Solution:
    def findPeakGrid(self, mat: List[List[int]]) -> List[int]:
        rows = len(mat)
        cols = len(mat[0])

        left = 0
        right = cols - 1

        while left <= right:
            mid = (left + right) // 2

            max_row = 0

            for i in range(rows):
                if mat[i][mid] > mat[max_row][mid]:
                    max_row = i

            if mid > 0 and mat[max_row][mid - 1] > mat[max_row][mid]:
                right = mid - 1

            elif mid < cols - 1 and mat[max_row][mid + 1] > mat[max_row][mid]:
                left = mid + 1

            else:
                return [max_row, mid]
