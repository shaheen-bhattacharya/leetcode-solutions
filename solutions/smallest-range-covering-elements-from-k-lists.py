class SegTree:
    def __init__(self, nums):
        self.n = len(nums)
        self.tree = [0] * (4*self.n)
        def build(nums):
            def dfs(node, l, r):
                if l == r:
                    self.tree[node] = nums[l]
                    return 
                m = (l+r)//2
                dfs(2*node, l, m)
                dfs(2*node+1, m+1, r)
                self.tree[node] = max(self.tree[2*node], self.tree[2*node+1])
            dfs(1, 0, self.n-1)
        build(nums)

    def update(self, idx, val):
        def dfs(node, l, r):
            if l == r:
                self.tree[idx] = val
                return 
            m = (l+r)//2
            if m <= idx:
                dfs(2*node, l, m)
            else:
                dfs(2*node+1, m+1, r)
            self.tree[node] = max(self.tree[2*node], self.tree[2*node+1])
        dfs(1, 0, self.n - 1)

    def query(self, ql, qr):
        def dfs(node, l, r):
            if qr < l or ql > r:
                return 0
            if l <= ql <= qr <= r:
                return self.tree[node]
            m = (l+r)//2
            return max(dfs(2*node,l,m), dfs(2*node+1,m+1,r))
        return dfs(1, 0, self.n-1)

class Solution:
    def smallestRange(self, nums: list[list[int]]) -> list[int]:
        k = len(nums)
        maxv = [nums[i][0] for i in range(k)]
        st = SegTree(maxv)
        heap = []
        for i, v in enumerate(maxv):
            heapq.heappush(heap, (-v, i))
        tot = 0
        for n2 in nums:
            tot += len(n2)
        res = st.query(0, k-1)
        while True:
            mv, i = heapq.heappop(heap)
            mv = -mv
            heapq.heappush(heap, (-nums[i].pop(), i))
            res = max(res, st.query(0, k-1))
            if len(nums[i]) == 0:
                break
        return res
            

            




