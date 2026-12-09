class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        best = 0

        l,r = 0, 0

        while r<len(prices):
            curr = prices[r] - prices[l]
            #while prices[r] < prices[l]:
                #l+=1
            if prices[r] < prices[l]:
                l=r  #decreeased that far- go to lowest l
                #only moves on cheaper price so l can end up on cheapest
            
            r+=1
            #print(curr)
            best= max(best, curr)
        return best

#prices=[2,1,2,1,0,1,2]
#l 2 1 2 1 0
#r 2 1 2 1 0 1, 1

#0,1