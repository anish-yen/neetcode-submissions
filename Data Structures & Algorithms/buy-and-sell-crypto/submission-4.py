class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        best = 0

        l,r = 0, 0

        while r<len(prices):
            curr = prices[r] - prices[l]
            while prices[r] < prices[l]:
                l+=1
            
            r+=1
            #print(curr)
            best= max(best, curr)
        return best

#prices=[2,1,2,1,0,1,2]
#l 2 1 2 1 0
#r 2 1 2 1 0 1, 1

#0,1