class Solution(object):
    def findWords(self, words):
        a='qwertyuiop'
        b='asdfghjkl'
        c="zxcvbnm"
        v=''
        l=[]
        for i in range(0,len(words)):
            w=words[i][0].lower()
            if w in a:
                v='a'
            elif w in b:
                v='b'
            elif w in c:
                v='c'
            
            is_valid = True
            if v == 'b':
                for k in range(0, len(words[i])):
                    if words[i][k].lower() not in b:
                        is_valid = False  
                        break
                if is_valid:  
                    l.append(words[i])   
                    
            elif v == 'a':
                for k in range(0, len(words[i])):
                    if words[i][k].lower() not in a:  
                        is_valid = False
                        break
                if is_valid:
                    l.append(words[i])   
                    
            elif v == 'c':  
                for k in range(0, len(words[i])):
                    if words[i][k].lower() not in c:
                        is_valid = False
                        break
                if is_valid:
                    l.append(words[i])
                    
        return l 



