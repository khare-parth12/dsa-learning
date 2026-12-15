# Leetcode 88

class Solution:
    # STL Approach
    def mergeSTL(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # if m == 0: nums1 = nums2
        # temp = []
        # i, j = 0, 0
        
        # while i < m and j < n:
        #     if nums1[i] <= nums2[j]:
        #         temp.append(nums1[i])
        #         i += 1
        #     else:
        #         temp.append(nums2[j])
        #         j += 1

        # while i < len(nums1) and nums1[i] != 0:
        #     temp.append(nums1[i])
        #     i += 1

        # while j < len(nums2):
        #     temp.append(nums2[j])
        #     j += 1

        # nums1 = temp

        i = 0
        while i < n:
            nums1[m+i] = nums2[i]
            i += 1

        nums1.sort()

    # Two Pointer Approach
    def mergeTwoPointer(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        i, j = m-1, n-1
        k = m+n-1

        while j>=0:
            if i >=0 and nums1[i] >= nums2[j]:
                nums1[k] = nums1[i]
                i -= 1

            else:
                nums1[k] = nums2[j]
                j -= 1
            
            k -= 1