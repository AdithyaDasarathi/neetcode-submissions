class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0 
        r = 1
        best = 0
        for r in range(len(prices)): 
            if prices[l] < prices[r]: 
                best = max(best, prices[r] - prices[l])
            else: 
                l = r
            r += 1
        
        return best
