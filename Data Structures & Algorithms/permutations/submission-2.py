class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []
        visited = set()
        def dfs():
            if len(subset) == len(nums):
                res.append(subset.copy())
                return

            for n in nums:
                if n not in subset:
                    visited.add(n)
                    subset.append(n)
                    dfs()                
                    subset.pop()
                    visited.remove(n)
        dfs()
        return res