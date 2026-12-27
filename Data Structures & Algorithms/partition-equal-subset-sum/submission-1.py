class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        s = sum(nums)
        
        if s % 2 != 0:
            return False

        sums = {0}
        target = s//2

        for n in nums:
            if n == target:
                return True
            next_sums = set()
            for s in sums:
                if (n + s) == target:
                    return True
                next_sums.add(n+s)
                next_sums.add(s)
            sums = next_sums
        return False