class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
            return False

        
        counts1= [0]*26
        counts2= [0]*26

        for i in range(len(t)):

            counts1[ord(s[i]) - ord('a')]+=1
            counts2[ord(t[i]) - ord('a')]+=1
        return counts2 == counts1
