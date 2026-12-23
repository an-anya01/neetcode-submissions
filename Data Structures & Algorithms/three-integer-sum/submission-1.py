class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res=set()
        i,j,k=0,1,len(nums)-1
        for i in range(len(nums)):
            j=i+1
            k=len(nums)-1
            while(j<k):
                if nums[i]+nums[j]+nums[k]==0:
                    tmp=[nums[i],nums[j],nums[k]]
                    res.add(tuple(tmp))
                    j+=1
                    k-=1
                elif nums[j]+nums[k]>-nums[i]:
                    k-=1
                else:
                    j+=1
        return list(res)