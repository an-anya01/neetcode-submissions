class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        ss=[0]*26
        for i in range(len(s)):
            ss[ord(s[i])-ord('a')]+=1
            ss[ord(t[i])-ord('a')]-=1

        for i in range(26):
            if ss[i]!=0:
                return False
        return True

        