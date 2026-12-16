class Solution:
    def letterCombinations(self, digits: str) -> list[str]:

        if not digits:
            return []

        letters = { '2':'abc', '3':'def', '4':'ghi', '5':'jkl', '6':'mno', '7':'pqrs', '8':'tuv', '9':'wxyz'}
        arr = [""]
        
        for d in digits:
            arr = [c + ch for c in arr for ch in letters[d]]
        return arr

        