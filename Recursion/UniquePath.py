# Leetcode 62

class Solution:
    # Brute Force - recursive, we get TLE
    def uniquePaths(self, m: int, n: int, i: int = 0, j: int = 0) -> int:
        if i>=m or j>=n: return 0
        if i == m-1 and j == n-1: return 1
        return self.uniquePaths(m, n, i+1, j) + self.uniquePaths(m, n, i, j+1)

    def factorial(self, n):
        if n <= 1: return 1
        return n * self.factorial(n-1)
    
    def uniquePaths(self, m: int, n: int) -> int:
        return self.factorial(m+n-2)//(self.factorial(m-1) * self.factorial(n-1))