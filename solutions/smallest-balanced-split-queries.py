class Solution:
    def balancedSplits(self, s: str, queries: list[str]) -> list[int]:
        qset = set(queries)
        corr = {}
        for cpair in qset:
            c1, c2 = cpair[0], cpair[1]
            sl = defaultdict(int)
            sr = defaultdict(int)
            for i in range(len(s)):
                if c1 <= s[i] <= c2:
                    sr[s[i]] += 1
            for i in range(len(s)):
                if c1 <= s[i] <= c2:
                    sl[s[i]] += 1
                if c1 <= s[i] <= c2:
                    sr[s[i]] -= 1
                if sr[s[i]] == 0:
                    del sr[s[i]]
                if len(sl) == len(sr):
                    corr[cpair] = i
                    break
            else:
                corr[cpair] = -1
        res = []
        for q in queries:
            res.append(corr[q])
        return res


            
