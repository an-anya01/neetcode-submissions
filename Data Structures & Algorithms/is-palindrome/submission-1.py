class Solution:
    def isPalindrome(self, s: str) -> bool:
        string=''
        i=0
        j=len(s)-1
        while (i<j):
            if (ord(s[i])>=ord('A') and ord(s[i])<=ord('Z')) or (ord(s[i])>=ord('0') and ord(s[i])<=ord('9')) or (ord(s[i])>=ord('a') and ord(s[i])<=ord('z')) :
                if (ord(s[j])>=ord('A') and ord(s[j])<=ord('Z')) or (ord(s[j])>=ord('0') and ord(s[j])<=ord('9')) or (ord(s[j])>=ord('a') and ord(s[j])<=ord('z')):
                    if s[i].lower()==s[j].lower():
                        i+=1
                        j-=1
                    else:
                        return False
                else:
                    j-=1
            else:
                i+=1
                
        
        return True
        
            
        