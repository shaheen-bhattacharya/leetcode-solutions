class Solution:
    def numBusesToDestination(self, routes: list[list[int]], source: int, target: int) -> int:
        found = False
        adj = defaultdict(list)
        for rt in routes:
            nr = len(rt)
            for i in range(nr):
                if rt[i] == source:
                    found = True
                adj[rt[i]].append(rt[(i+1)%nr])

        if not found:
            return -1 
        dist = defaultdict(lambda: inf)
        heap = [(0, source)]
        dist[source] = 0
        while heap:
            cost, node = heapq.heappop(heap)
            for nei in adj[node]:
                nc = cost + 1
                if nc < dist[nei]:
                    dist[nei] = nc
                    heapq.heappush(heap, (dist[nei], nei))
        return dist[target] if target in dist else -1
