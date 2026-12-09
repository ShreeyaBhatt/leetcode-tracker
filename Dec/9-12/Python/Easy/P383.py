class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        dictionary = {}

        for char in magazine:
            dictionary[char] = dictionary.get(char, 0) + 1

        for char in ransomNote:
            if dictionary.get(char, 0) == 0:
                return False
            dictionary[char] -= 1

        return True