class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool: 
        if len(s1)>len(s2):
            return False
        dic2=[0]*26
        dic=[0]*26
        for i in range(len(s1)):
            dic[ord(s1[i])-ord('a')]+=1
            dic2[ord(s2[i])-ord('a')]+=1
        l=0
        r=len(s1)-1
        while(r<len(s2)):
            if dic2==dic:
                return True
            dic2[ord(s2[l])-ord('a')]-=1
            r+=1
            if r<len(s2):
                dic2[ord(s2[r])-ord('a')]+=1
            l+=1
        
        return False



        