class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
            
        par = {n:n for n in nums}
        rank = {n: 1 for n in nums}

        def find(x):
            while x != par[x]:
                par[x] = par[par[x]]
                x = par[x]
            return par[x]
        
        def union(x1, x2, max_size):
            p1, p2 = find(x1), find(x2)

            if p1 == p2:
                return max_size
            
            if rank[p1] >= rank[p2]:
                par[p2] = p1
                rank[p1] += rank[p2]
                max_size = max(max_size, rank[p1])
            else:
                par[p1] = p2
                rank[p2] += rank[p1]
                max_size = max(max_size, rank[p2])
            return max_size

        max_size = 1
        for n in par:
            if n+1 in par:
                max_size = union(n, n+1, max_size)

        return max_size


            
