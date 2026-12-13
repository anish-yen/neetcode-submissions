class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        pre = ""
        for i in range(len(strs[0])):
            for s in strs[1:]:
                if i>= len(s) or s[i] != strs[0][i]:
                    return pre #breaking condition
            #add after
            pre+=strs[0][i]

        return pre

    #vertical/col traversal