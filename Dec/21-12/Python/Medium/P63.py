class Solution:
    def uniquePathsWithObstacles(self, g):
        rows = len(g)
        cols = len(g[0])

        dp = [[0]*cols for _ in range(rows)]

        dp[0][0] = 1 if g[0][0] == 0 else 0

        for i in range(1,rows):
            if g[i][0] == 0:
                dp[i][0] = dp[i-1][0]

        for i in range(1,cols):
            if g[0][i] == 0:
                dp[0][i] = dp[0][i-1]

        for i in range(1,rows):
            for j in range(1,cols):
                if g[i][j] == 1:
                    dp[i][j] = 0
                else:
                    dp[i][j] = dp[i-1][j]+dp[i][j-1]
                    
        return dp[rows-1][cols-1]