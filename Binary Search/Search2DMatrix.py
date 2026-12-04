# Leetcode 74

class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        top, bot = 0, len(matrix) - 1
        while top <= bot:
            mid = (top + bot)//2
            if target >= matrix[mid][0] and target <= matrix[mid][-1]:
                break
            elif target < matrix[mid][0]:
                bot = mid - 1
            else:
                top = mid + 1

        row = mid
        left, right = 0, len(matrix[0]) - 1
        while left <= right:
            mid = (left + right)//2
            if target == matrix[row][mid]:
                return True
            elif target < matrix[row][mid]:
                right = mid - 1
            else:
                left = mid + 1

        return False