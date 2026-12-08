class Solution:
    def intersect(self, nums1, nums2):
        result = []
        if len(nums1) <= len(nums2):
            small, large = nums1, nums2
        else:
            small, large = nums2, nums1
        visited = [False] * len(large)
        for num in small:
            for j in range(len(large)):
                if not visited[j] and num == large[j]:
                    result.append(num)
                    visited[j] = True
                    break
        return result