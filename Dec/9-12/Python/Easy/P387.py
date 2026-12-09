class Solution(object):
    def firstUniqChar(self, s):
        count = [0] * 26

        for char in s:
            count[ord(char) - 97] += 1

        for i in range(len(s)):
            if count[ord(s[i]) - 97] == 1:
                return i

        return -1