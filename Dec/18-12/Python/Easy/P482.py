class Solution:
    def licenseKeyFormatting(self, s, k):
        n = len(s)
        count = 0
        ans = ['']
        for i in reversed(range(n)):
            if (s[i] != '-'):
                ans += s[i].upper()
                count = count + 1
                if (count == k):
                    count = 0
                    ans += '-'
     
        # Make sure that the last character is not a dash
        if (len(ans) > 0 and ans[len(ans)-1] == '-'):
            ans = ans[:-1]
        # Reversing the string
        ans = ans[::-1]
        result = "".join(ans)
        return result