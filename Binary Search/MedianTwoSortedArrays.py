# Leetcode 04

class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        if len(nums1) > len(nums2): self.findMedianSortedArrays(nums2, nums1)

        m, n = len(nums1), len(nums2)
        low, high, h = 0, m, (m+n+1)//2

        while low <= high:
            c1 = (low + high)//2
            c2 = h - c1
            l1 = -1000000 if c1 == 0 else nums1[c1-1]
            l2 = -1000000 if c2 == 0 else nums2[c2-1]
            r1 = 1000000 if c1 == m else nums1[c1]
            r2 = 1000000 if c2 == n else nums2[c2]

            if l1<=r2 and l2<=r1:
                if (m + n)%2 == 0: return (max(l1, l2) + min(r1, r2)) / 2.0
                return max(l1, l2)
            elif l1 > r2: high = c1 - 1
            else: low = c1 + 1
            