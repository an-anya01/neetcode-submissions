class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l=0
        r=1
        max_prof=0
        for r in range(len(prices)):
            profit=prices[r]-prices[l]
            max_prof=max(profit,max_prof)
            if prices[r]-prices[l]<0:
                l=r
            
        return max_prof
