class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        seen = defaultdict(lambda: inf)
        n = len(nums)
        curr = 0
        res = -inf
        for i in range(n):
            num = nums[i]
            curr += num
            v1 = num - k
            v2 = num + k
            res = max(res, curr - seen[v1] + v1)
            res = max(res, curr - seen[v2] + v2)
            seen[num] = min(seen[num], curr)
        return res if res != -inf else 0
