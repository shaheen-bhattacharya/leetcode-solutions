class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        coins.sort()
        n = len(coins)

        j = 0
        res = max(min(k, r - l + 1) * c for l, r, c in coins)
        amt = 0

        for i in range(n):
            while j < n and coins[j][1] - coins[i][0] < k:
                amt += (coins[j][1] - coins[j][0] + 1) * coins[j][2]
                j += 1
            if j < n:
                left = max(0, min(coins[j][1] - coins[j][0] + 1, coins[i][0] + k - coins[j][0])) * coins[j][2]
                res = max(res, amt + left)
            if j > i:
                amt -= (coins[i][1] - coins[i][0] + 1) * coins[i][2]
            else:
                j = i + 1

        j = n - 1
        amt = 0
        for i in range(n - 1, -1, -1):
            while j >= 0 and coins[i][1] - coins[j][0] < k:
                amt += (coins[j][1] - coins[j][0] + 1) * coins[j][2]
                j -= 1
            if j >= 0:
                left = max(0, min(coins[j][1] - coins[j][0] + 1, coins[j][1] - (coins[i][1] - k))) * coins[j][2]
                res = max(res, amt + left)
            if j < i:
                amt -= (coins[i][1] - coins[i][0] + 1) * coins[i][2]
            else:
                j = i - 1
        return res