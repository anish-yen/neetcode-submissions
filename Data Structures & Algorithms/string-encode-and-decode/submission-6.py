class Solution:

    def encode(self, strs: List[str]) -> str:

        res = ""

        for s in strs:
            res += str(len(s)) + "#" + s
        return res 

    def decode(self, s: str) -> List[str]:
        14#neetcode

        res =[] #while loop dont know input length
        i= 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j+=1
            if s[j] == "#":
                count = int(s[i:j])
                res.append(s[j+1:j+count+1])
                i = j+count+1
        return res