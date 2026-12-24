class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        res = []
        stack = []
        mapping = {}
        
        for n in nums2:
            while stack and n > stack[-1]:
                mapping[stack.pop()] = n
            stack.append(n)
            
        while stack:
            mapping[stack.pop()] = -1
            
        for n in nums1:
            res.append(mapping[n])

        return res
        