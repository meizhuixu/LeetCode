class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        if n == 0:
            return ['']

        res = []
        for i in range(n):
            for l in self.generateParenthesis(i):
                for r in self.generateParenthesis(n - 1 - i):
                    res.append(f'({l}){r}')

        return res

        
        