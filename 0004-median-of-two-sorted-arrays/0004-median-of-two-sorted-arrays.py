class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        low, high = 0, m

        while low <= high:
            i = (low + high) // 2
            j = (m + n + 1) // 2 - i

            a = float('-inf') if i == 0 else nums1[i - 1]
            b = float('-inf') if j == 0 else nums2[j - 1]

            c = float('inf') if i == m else nums1[i]
            d = float('inf') if j == n else nums2[j]

            if a <= d and b <= c:
                if (m + n) % 2 == 0:
                    return (max(a, b) + min(c, d)) / 2.0
                return float(max(a, b))

            elif a > d:
                high = i - 1
            else:
                low = i + 1

        return 0.0