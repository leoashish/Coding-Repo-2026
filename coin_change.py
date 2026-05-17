from typing import List

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # unbounded knapsack / minimum coin change
        n = len(coins) + 1
        m = amount + 1

        INF = float('inf')
        dp = [[INF] * n for _ in range(m)]

        for j in range(n):
            dp[0][j] = 0

        for i in range(1, m):
            for j in range(1, n):
                # don't use this coin type
                dp[i][j] = dp[i][j-1]

                # use this coin type again (unlimited supply)
                if i >= coins[j-1] and dp[i - coins[j-1]][j] != INF:
                    dp[i][j] = min(dp[i][j], 1 + dp[i - coins[j-1]][j])

        return dp[amount][n-1] if dp[amount][n-1] != INF else -1
    
print(Solution().coinChange([1,2,5], 11))
print(Solution().coinChange([2], 3))
print(Solution().coinChange([1], 0))
print(Solution().coinChange([1], 1))


                
