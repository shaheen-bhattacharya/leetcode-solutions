class SegTree:
    def __init__(self, nums):
        self.n = len(nums)
        self.tree = [(0,inf)] * (4*self.n)
        def build(nums):
            def dfs(node, l, r):
                if l == r:
                    self.tree[node] = (nums[l], nums[l])
                    return 
                m = (l+r)//2
                dfs(2*node, l, m)
                dfs(2*node+1, m+1, r)
                self.tree[node] = (max(self.tree[2*node][0], self.tree[2*node+1][0]), min(self.tree[2*node][1], self.tree[2*node+1][1]))
            dfs(1, 0, self.n-1)
        build(nums)

    def update(self, idx, val):
        def dfs(node, l, r):
            if l == r:
                self.tree[node] = (val, val)
                return 
            m = (l+r)//2
            if idx <= m:
                dfs(2*node, l, m)
            else:
                dfs(2*node+1, m+1, r)
            self.tree[node] = (max(self.tree[2*node][0], self.tree[2*node+1][0]), min(self.tree[2*node][1], self.tree[2*node+1][1]))
        dfs(1, 0, self.n - 1)

    def query(self, ql, qr):
        def dfs(node, l, r):
            if qr < l or ql > r:
                return (0,inf)
            if ql <= l and r <= qr:
                return self.tree[node]
            m = (l+r)//2
            vl, vr = dfs(2*node,l,m), dfs(2*node+1, m+1,r)
            return (max(vl[0], vr[0]), min(vl[1], vr[1]))
        return dfs(1, 0, self.n-1)

class Solution:
    def smallestRange(self, nums: list[list[int]]) -> list[int]:
        k = len(nums)
        maxv = []
        for i in range(k):
            maxv.append(nums[i].pop())
        st = SegTree(maxv)
        heap = []
        for i, v in enumerate(maxv):
            heapq.heappush(heap, (-v, i))
        tot = 0
        for n2 in nums:
            tot += len(n2)

        mx, mn = st.query(0, k-1)
        res = [mn, mx]

        while True:
            mv, i = heapq.heappop(heap)
            mv = -mv
            if len(nums[i]) == 0:
                break
            lst = nums[i].pop()
            heapq.heappush(heap, (-lst, i))
            st.update(i, lst)
            mx, mn = st.query(0, k-1)
            if mx-mn<res[1]-res[0]:
                res = [mn,mx]
            elif mx-mn==res[1]-res[0] and mn < res[0]:
                res = [mn,mx]
            
        return res
            

            




