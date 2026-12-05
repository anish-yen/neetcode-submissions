class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        #subproblem reuse most seen table
        dp = []
        for i in range(len(text1) + 1):
            dp.append([0] * (len(text2) + 1))  #initialize dp


        #iterate reverse order for bottom up

        for i in range(len(text1)-1, -1, -1):
            for j in range(len(text2)-1, -1, -1):

        #if match fkrst characterscheck diagnoal part of table  (add 1)
                if text1[i] ==text2[j]:
                    dp[i][j] = 1 + dp[i+1][j+1]

        #out of bounds default ot zero
        #if down/up first chars didnt match
                else:
                    dp[i][j] =max(dp[i][j+1], dp[i+1][j])
        return dp[0][0]


        #bottom up reverse order- solve everything small first and then bring up

        #2 cases if char match vs not match
