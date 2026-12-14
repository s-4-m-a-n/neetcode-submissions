class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        digit_to_char = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        subset = []
        digits = list(digits)
        def dfs(i):
            if len(subset) == len(digits):
                res.append("".join(subset))
                return
            
            for c in digit_to_char[digits[i]]:
                subset.append(c)
                dfs(i+1)
                subset.pop()
        
        if digits:
            dfs(0)
        
        return res