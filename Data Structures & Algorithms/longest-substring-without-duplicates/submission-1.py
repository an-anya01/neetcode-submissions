class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hsh=set()
        l,r=0,0
        max_length=0
        while(r<len(s)):
            if s[r] in hsh:
                while(s[r] in hsh):
                    hsh.remove(s[l])
                    l+=1
            hsh.add(s[r])
            max_length=max(max_length,r-l+1)
            r+=1
        return max_length
            
        