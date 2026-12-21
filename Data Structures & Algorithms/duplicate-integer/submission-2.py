class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # nums.sort()
        # print(nums)
        # for i in range(0,len(nums)-1):
        #     if nums[i]==nums[i+1]:
        #         return True
        # return False
        # res=set()
        # for i in range(len(nums)):
        #     if nums[i] in res:
        #         return True
        #     res.add(nums[i])
        # return False

        return len(set(nums))<len(nums)