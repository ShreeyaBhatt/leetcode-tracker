class Solution(object):
    def isScramble(self, s1, s2):
        memo = {}

        def solve(a, b):
            if a == b:
                return True

            if len(a) != len(b):
                return False

            if sorted(a) != sorted(b):
                return False

            key = (a, b)

            if key in memo:
                return memo[key]

            n = len(a)

            for i in range(1, n):

                # Case 1: No swap
                if (solve(a[:i], b[:i]) and
                    solve(a[i:], b[i:])):
                    memo[key] = True
                    return True

                # Case 2: Swap
                if (solve(a[:i], b[n-i:]) and
                    solve(a[i:], b[:n-i])):
                    memo[key] = True
                    return True

            memo[key] = False
            return False

        return solve(s1, s2)