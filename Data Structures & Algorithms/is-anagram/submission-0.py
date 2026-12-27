class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sString = {}
        tString = {}

        for letter in s:
            if letter not in sString:
                sString[letter] = 1
            else:
                sString[letter] += 1
        for letter in t:
            if letter not in tString:
                tString[letter] = 1
            else:
                tString[letter] += 1
        return sString == tString
