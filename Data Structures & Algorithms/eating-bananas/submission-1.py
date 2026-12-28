class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # 1,2,3,4,5,6 h=12
        # 2
        # k=min(max_value)
        # min_k=1
        # 6*size/h
        summ=0
        for i in piles:
            summ+=i
        i,j=math.ceil(float(summ/h)),max(piles)
        res=j
        while(i<=j):
            mid=i+((j-i)//2)
            hrs=0
            for l in piles:
                hrs+=math.ceil(float(l)/mid)
            if hrs<=h:
                res=mid
                j=mid-1
            else:
                i=mid+1
            
        return res




