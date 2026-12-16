class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []
        def dfs(n_list):
            if len(subset) == len(nums):
                res.append(subset.copy())
                return
            
            for n in set(n_list):
                subset.append(n)
                non_visited = n_list.copy()
                non_visited.remove(n)

                dfs(non_visited)
                subset.pop()
            
        dfs(nums)
        return res

        