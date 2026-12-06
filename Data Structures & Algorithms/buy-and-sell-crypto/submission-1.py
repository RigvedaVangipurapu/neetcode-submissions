class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        currmin = prices[0]
        maxprofit = 0

        for p in prices:

            if p < currmin:
                currmin = p
            
            maxprofit = max(maxprofit , p - currmin)

        return maxprofit

            
        