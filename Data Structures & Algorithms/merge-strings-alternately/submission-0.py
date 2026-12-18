class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
            res = []
            # Two pointers starting at the "head" (index 0) of each string
            i, j = 0, 0
            n, m = len(word1), len(word2)
            
            # Loop while BOTH strings still have characters (like while l1 and l2:)
            while i < n and j < m:
                res.append(word1[i])
                i += 1
                
                res.append(word2[j])
                j += 1
                
            # Append the remaining characters (like tail.next = l1 or l2)
            if i < n:
                res.append(word1[i:])
            if j < m:
                res.append(word2[j:])
                
            return "".join(res)