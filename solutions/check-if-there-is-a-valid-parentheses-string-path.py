class Solution:
    def hasValidPath(self, grid: list[list[str]]) -> bool:
        rows, cols = len(grid), len(grid[0])
        if (rows+cols)%2 == 0 or grid[0][0] == ")":
            return False

        dp = [[[0]*(rows+cols) for _ in range(cols)] for _ in range(rows)]
        dp[0][0][1] = 1
        for r in range(rows):
            for c in range(cols):
                if (r, c) == (0,0):
                    continue 
                if r > 0:
                    for d in range(rows+cols):
                        if grid[r][c] == "(" and d + 1 < rows+cols:
                            dp[r][c][d+1] += dp[r-1][c][d]
                        if grid[r][c] == ")" and d - 1 >= 0:
                            dp[r][c][d-1] += dp[r-1][c][d]
                if c > 0:
                    for d in range(rows+cols):
                        if grid[r][c] == "(" and d + 1 < rows+cols:
                            dp[r][c][d+1] += dp[r][c-1][d]
                        if grid[r][c] == ")" and d - 1 >= 0:
                            dp[r][c][d-1] += dp[r][c-1][d]
        # print(dp)
        return dp[-1][-1][0] > 0

                        
        