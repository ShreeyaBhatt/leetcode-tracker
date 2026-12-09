class Solution(object):
    def findTheDifference(self, s, t):
        x = 0
        for c in s + t:
            x ^= ord(c)
        return chr(x)