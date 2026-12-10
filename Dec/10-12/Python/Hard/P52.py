class Solution:
    def totalNQueens(self, n):
        full = (1 << n) - 1

        def solve(cols, left, right):
            if cols == full:
                return 1

            count = 0
            pos = full & ~(cols | left | right)

            while pos:
                bit = pos & -pos
                pos -= bit

                count += solve(
                    cols | bit,
                    (left | bit) << 1,
                    (right | bit) >> 1
                )

            return count

        return solve(0, 0, 0)