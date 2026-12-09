class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        best = 0

        l,r = 0, 0

        while r<len(prices):
            curr = prices[r] - prices[l]
            if prices[r] < prices[l]:
                l+=1
            best= max(best, curr)
            r+=1
        return best

