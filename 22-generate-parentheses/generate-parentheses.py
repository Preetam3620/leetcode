class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        _open, _close = 0, 0
        res = []
        stack = []
        def dfs(_open, _close):
            if _open == _close and _open == n:
                res.append("".join(stack))
                return

            if _open < n:
                stack.append("(")
                dfs(_open + 1, _close)
                stack.pop()

            if _close < _open:
                stack.append(")")
                dfs(_open, _close + 1)
                stack.pop()
                
        dfs(0, 0)
        return res