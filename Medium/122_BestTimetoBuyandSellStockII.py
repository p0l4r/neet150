class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        maxProfit = 0

        for i in range(1,len(prices)):
            if prices[i-1] < prices[i]: 
                maxProfit = maxProfit + prices[i]-prices[i-1]
            else:
                continue
        
        return maxProfit if maxProfit > 0 else 0