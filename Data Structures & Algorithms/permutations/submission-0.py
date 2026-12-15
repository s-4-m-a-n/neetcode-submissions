class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []
        def dfs(n_list):
            if len(subset) == len(nums):
                res.append(subset.copy())
                return

            for n in n_list:
                subset.append(n)
                
                non_visited = n_list.copy()
                non_visited.remove(n)

                dfs(non_visited)
                non_visited.append(n)
                
                subset.pop()

        dfs(nums)
        return res
