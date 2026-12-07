class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        #find max through binary search
        #check how many hours at speed, add up, make sure not hours 

       largest= max(piles)

        #speed 1-largest piple 
        # start with speed, skipp speed

       #speed ranges slowst 1- fastest

       l,r = 1, largest

       while l<=r:
         mid = (l+r)//2 # speed its trying
         hours = 0
         for i in range(len(piles)):
            hours+= (piles[i] + mid-1 )//mid #key intuition
         if hours > h:
            l = mid+1
         elif hours <= h: #keep going want to find best speed
            r = mid-1
       return l #lower speed