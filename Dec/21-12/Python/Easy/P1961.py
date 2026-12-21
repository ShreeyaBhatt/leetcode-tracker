class Solution:
    def isPrefixString(self, s, words):
        stack = list(s[::-1])

        for word in words:
            for ch in word:
                if not stack:
                    return False
                
                if ch == stack[-1]:
                    stack.pop()
                else:
                    return False
            if not stack:
                return True
    
        return False