class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        coins.sort()
        n = len(coins)

        prefix = [0] * (n + 1)
        for i in range(n):
            l, r, c = coins[i]
            prefix[i + 1] = prefix[i] + (r - l + 1) * c

        res = 0

        # Window starts at an interval's left endpoint
        j = 0
        for i in range(n):
            start = coins[i][0]
            end = start + k - 1

            while j < n and coins[j][1] <= end:
                j += 1

            total = prefix[j] - prefix[i]

            if j < n and coins[j][0] <= end:
                total += (end - coins[j][0] + 1) * coins[j][2]

            res = max(res, total)

        # Window ends at an interval's right endpoint
        j = 0
        for i in range(n):
            start = coins[i][1] - k + 1
            end = coins[i][1]

            while j < n and coins[j][1] < start:
                j += 1

            total = prefix[i + 1] - prefix[j]

            if j < i + 1 and coins[j][0] < start:
                total -= (start - coins[j][0]) * coins[j][2]

            res = max(res, total)

        return res