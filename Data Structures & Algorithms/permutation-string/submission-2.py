from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        allowed = len(s1)
        counts = Counter(s1)
        seen = {}
        l,r =0,0
        while r <len(s2):
            print(seen)
            if s2[r] not in seen:
                seen[s2[r]] =1
                
            else:
                seen[s2[r]] +=1
            while (r-l+1) > allowed:
                seen[s2[l]]-=1
                if seen[s2[l]] == 0:
                    del seen[s2[l]]
                l+=1

            if seen == counts:
                        return True
            r+=1
        return False
