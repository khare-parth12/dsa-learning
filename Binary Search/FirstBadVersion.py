# Leetcode 278

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    # Brute Force
    def firstBadVersionBrute(self, n: int) -> int:
        for i in range(1, n+1):
            if isBadVersion(i):
                return i

    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n
        while left < right:
            mid = (left + right)//2
            if not isBadVersion(mid):
                left = mid + 1
            else:
                right = mid

        return left