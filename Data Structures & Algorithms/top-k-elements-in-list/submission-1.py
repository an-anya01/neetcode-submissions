class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dt={}
        for i in nums:
            if i in dt:
                dt[i]+=1
            else:
                dt[i]=1
        
        res=sorted(dt.keys(),key=lambda x:dt[x],reverse=True)
        return res[:k]
        


            








        