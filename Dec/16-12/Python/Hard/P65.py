class Solution:
    def isNumber(self, s):
        try:
            return (float(s) or float(s) == 0) and not ('n' in s or 'N' in s)
        except:
            return False