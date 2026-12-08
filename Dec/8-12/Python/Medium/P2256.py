class Solution:
    def minimumAverageDifference(self, nums):
        n = len(nums)
        left = 0
        right = sum(nums)

        best = float('inf')
        answer = 0

        for i, num in enumerate(nums):
            left += num
            right -= num

            left_avg = left // (i + 1)
            right_avg = right // (n - i - 1) if i < n - 1 else 0

            diff = abs(left_avg - right_avg)

            if diff < best:
                best = diff
                answer = i

        return answer