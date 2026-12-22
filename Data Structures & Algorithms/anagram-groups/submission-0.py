class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dt={}
        for s in strs:
            arr=[0]*26
            for i in range(len(s)):
                arr[ord(s[i])-ord('a')]+=1
            arr=tuple(arr)
            if arr in dt:
                dt[arr].append(s)
            else:
                dt[arr]=[s]
        return list(dt.values())


        
    
