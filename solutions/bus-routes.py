class Solution:
    def numBusesToDestination(self, routes: list[list[int]], source: int, target: int) -> int:
        found = False
        adj = defaultdict(list)
        corr = defaultdict(set)
        dp = defaultdict(lambda: inf)
        n = len(routes)
        costs = [set() for _ in range(n)]

        for idx, rt in enumerate(routes):
            nr = len(rt)
            for i in range(nr):
                costs[idx].add(rt[i])
                corr[rt[i]].add(idx)
                if rt[i] == source:
                    found = True
                adj[rt[i]].append((rt[(i+1)%nr], idx))

        # print(costs)
        # print(corr)
        q = deque()
        dist = [inf] * n
        for idx in corr[source]:
            q.append((source, idx))
            dist[idx] = 0

        print(adj)
        while q:
            node, idx = q.popleft()
            print(node, idx)
            if target in costs[idx]:
                return dist[idx]
            for nei, nidx in adj[node]:
                ncost = dist[idx] + 1
                if ncost < dist[nidx]:
                    dist[nidx] = ncost
                    q.append((nei, nidx))

        return -1

            
            

        