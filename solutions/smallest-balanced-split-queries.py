class Solution:
    def balancedSplits(self, s: str, queries: list[str]) -> list[int]:
        n = len(s)

        first = [n] * 26
        last = [-1] * 26

        for i, c in enumerate(s):
            x = ord(c) - 97
            first[x] = min(first[x], i)
            last[x] = i

        corr = {}

        for q in set(queries):
            a = ord(q[0]) - 97
            b = ord(q[1]) - 97

            # Total eligible distinct characters
            total = sum(last[c] != -1 for c in range(a, b + 1))

            def diff(i):
                left = 0
                for c in range(a, b + 1):
                    if first[c] <= i:
                        left += 1

                return 2 * left - total

            # Find first index where diff(i) >= 0
            lo, hi = 0, n - 2
            ans = -1

            while lo <= hi:
                mid = (lo + hi) // 2

                if diff(mid) >= 0:
                    hi = mid - 1
                else:
                    lo = mid + 1

            # lo is the first index where diff >= 0
            if lo < n - 1 and diff(lo) == 0:
                ans = lo

            corr[q] = ans

        return [corr[q] for q in queries]