class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        combs = []

        def dfs(start):
            if len(combs) == k:
                res.append(combs.copy())
                return

            for i in range(start, n+1):
                combs.append(i)
                dfs(i+1)
                combs.pop()

        dfs(1)
        return res