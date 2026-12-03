class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest_seq = 0
        for n in nums:
            if n-1 not in nums:
                seq_len = 1
                t = n+1
                while t in nums:
                    seq_len += 1
                    t += 1
                longest_seq = max(longest_seq, seq_len)
        return longest_seq
