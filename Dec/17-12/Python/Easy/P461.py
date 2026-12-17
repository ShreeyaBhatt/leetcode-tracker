class Solution:
    def hammingDistance(self, x, y):
        n = x ^ y
        count = 0

        while n:
            n &= n - 1
            count += 1

        return count
