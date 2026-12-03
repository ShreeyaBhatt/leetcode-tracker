class NumArray(object):
    def __init__(self, nums):
        self.prefixSum = [0] * (len(nums) + 1)
        for i in xrange(len(nums)):
            self.prefixSum[i + 1] = self.prefixSum[i] + nums[i]

    def sumRange(self, left, right):
        return self.prefixSum[right + 1] - self.prefixSum[left]
