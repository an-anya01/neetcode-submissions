class Solution:
    def isPalindrome(self, s: str) -> bool:
        string=''
        for i in s:
            if (ord(i)>=ord('A') and ord(i)<=ord('Z')) or (ord(i)>=ord('0') and ord(i)<=ord('9')) or (ord(i)>=ord('a') and ord(i)<=ord('z')):
                string+=i.lower()
        
        
        string1=''
        for i in range(len(string)-1,-1,-1):
            string1+=string[i]
        
        return string1==string
        
            
        