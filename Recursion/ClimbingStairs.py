# Leetcode 70

class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n

        prev0, prev1 = 1, 2

        for i in range(3, n+1):
            temp = prev0 + prev1
            prev0 = prev1
            prev1 = temp

        return prev1