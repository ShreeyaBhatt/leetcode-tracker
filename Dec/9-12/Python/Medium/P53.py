class Solution:
    def maxSubArray(self, nums):
        ans = nums[0]
        cur_sum = nums[0]

        for i in range(1, len(nums)):
            cur_sum = max(nums[i], cur_sum + nums[i])
            ans = max(ans, cur_sum)

        return ans