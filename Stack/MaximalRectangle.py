# Leetcode 85

class Solution:
    # TLE - need a better solution       
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        if not matrix: return 0

        rows = len(matrix)
        cols = len(matrix[0])
        heights = [0] * (cols + 1)
        maxArea = 0

        for i in range(rows):
            for j in range(cols):
                heights[j] = heights[j] + 1 if matrix[i][j] == '1' else 0

            n = len(heights)
            for i in range(n):
                for j in range(i, n):
                    minHeight = min(heights[k] for k in range(i, j+1))
                    area = minHeight * (j - i + 1)
                    if area > maxArea: maxArea = area

        return maxArea

    # Optimal Approach
    def maximalRectangleOptimal(self, matrix: list[list[str]]) -> int:
        if not matrix: return 0

        rows = len(matrix)
        cols = len(matrix[0])
        heights = [0] * (cols + 1)
        maxArea = 0

        for i in range(rows):
            for j in range(cols):
                heights[j] = heights[j] + 1 if matrix[i][j] == '1' else 0

            n = len(heights)
            stack = []
            for i in range(n):
                while stack and heights[i] < heights[stack[-1]]:
                    h = heights[stack.pop()]
                    w = i if not stack else i - stack[-1] - 1
                    maxArea = max(maxArea, h * w)
                stack.append(i)

        return maxArea