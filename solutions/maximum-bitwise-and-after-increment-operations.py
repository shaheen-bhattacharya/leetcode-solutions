class Solution:
    def maximumAND(self, nums: List[int], k: int, m: int) -> int:
        groups = defaultdict(set)
        for i, num in enumerate(nums):
            while num > 0:
                lb = num & -num
                groups[lb].add(i)
                num -= lb
        print(groups)
            