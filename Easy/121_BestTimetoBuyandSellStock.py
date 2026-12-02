class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        maxProfit = 0
        minPrice = 100000
        profit = 0

        for i,v in enumerate(prices):
            if minPrice > v:
                minPrice = v
            profit = v - minPrice
            if maxProfit < profit:
                maxProfit = profit
                
        return maxProfit if maxProfit > 0 else 0