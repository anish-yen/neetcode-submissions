class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        seen = {}

        best = 0

        l,r = 0, 0

        while r< len(s):
           
            
            if s[r] not in seen:
                seen[s[r]] =1
                
            else:
                seen[s[r]]+=1
                
                while max(seen.values()) >1:
                    seen[s[l]]-=1
                    l+=1
            
            best = max(best, (r-l+1))
            #print(best, l, r)
            r+=1
            
        return best
        #"zxyzxyz"



        