class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        l = []
        s = set(nums)
        n = len(nums) + 1

        for i in range(1, n):
            if i not in s:
                l.append(i)

        return l