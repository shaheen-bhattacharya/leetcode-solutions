from bisect import bisect_right

class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        coins.sort()
        n = len(coins)
        starts = [c[0] for c in coins]
        ends = [c[1] for c in coins]
        pref = [0] * (n + 1)
        for i, (l, r, c) in enumerate(coins):
            pref[i + 1] = pref[i] + (r - l + 1) * c

        res = 0
        # Case 1: window starts at coins[i][0] -> [l, l + k - 1]
        for i, (l, r, c) in enumerate(coins):
            end = l + k - 1
            idx = bisect_right(ends, end) - 1
            total = pref[max(idx, i)] - pref[i]
            if idx + 1 < n and coins[idx + 1][0] <= end:
                total += (end - coins[idx + 1][0] + 1) * coins[idx + 1][2]
            res = max(res, total)

        # Case 2: window ends at coins[i][1] -> [r - k + 1, r]
        for i, (l, r, c) in enumerate(coins):
            start = r - k + 1
            idx = bisect_right(starts, start) - 1
            total = pref[i + 1] - pref[max(idx + 1, i)]
            if idx >= 0 and coins[idx][1] >= start:
                total += (coins[idx][1] - start + 1) * coins[idx][2]
            res = max(res, total)

        return res