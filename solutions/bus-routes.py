from collections import defaultdict, deque

class Solution:
    def numBusesToDestination(self, routes, source, target):
        if source == target:
            return 0

        corr = defaultdict(set)

        for idx, rt in enumerate(routes):
            for stop in rt:
                corr[stop].add(idx)

        q = deque()
        visited = set()

        for route in corr[source]:
            q.append((route, 1))
            visited.add(route)

        while q:
            route, buses = q.popleft()

            if target in routes[route]:
                return buses

            for stop in routes[route]:
                for nxt_route in corr[stop]:
                    if nxt_route not in visited:
                        visited.add(nxt_route)
                        q.append((nxt_route, buses + 1))

        return -1