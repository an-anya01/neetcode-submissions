class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res={}
        for i in range(len(nums)):
            if nums[i] in res:
                res[nums[i]]+=1
            else:
                res[nums[i]]=1
        
        sorted_res = sorted(res, key=lambda x: res[x], reverse=True)
        return sorted_res[:k]






        