class Solution:
    def convertToBase7(self, num):
        if num == 0:
            return '0'

        n = abs(num)
        digits = []

        while n:
            n, remainder = divmod(n, 7)
            digits.append(str(remainder))

        if num < 0:
            digits.append('-')

        return ''.join(reversed(digits))
