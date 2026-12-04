class Solution:
    def uniquePaths(self, m: int, n: int) -> int:

        #each cell sum o fpaths from above and left
        #fill dp idea each table top plus left
        #top and left

        dp = [] #make array for each row top row left all ones

        for i in range(m):
            row = []
            for j in range(n): #only top edge left only one way to reach stright
                row.append(1)
            dp.append(row)

        for i in range(m):
            for j in range(n):
                if i == 0 or j == 0:
                    continue
                dp[i][j] = dp[i-1][j] + dp[i][j-1]
        return dp[m-1][n-1]


        