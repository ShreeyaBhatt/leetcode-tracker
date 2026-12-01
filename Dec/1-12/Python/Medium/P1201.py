from fractions import gcd

class Solution:
    def nthUglyNumber(self, n, a, b, c):
        def fit(cand):
            count = (cand // a) + (cand // b) + (cand // c) \
                    - (cand // ab) - (cand // ac) - (cand // bc) \
                    + (cand // abc)
            return count >= n

        ab = a * b // gcd(a, b)
        ac = a * c // gcd(a, c)
        bc = b * c // gcd(b, c)
        abc = a * bc // gcd(a, bc)

        left, right = 1, n * min(a, b, c)

        while left < right:
            mid = left + (right - left) // 2

            if fit(mid):
                right = mid
            else:
                left = mid + 1

        return left