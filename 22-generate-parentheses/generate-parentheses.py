class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res=[]
        def backtrack(curr,opened,close):
            if len(curr)==(n*2):
                res.append("".join(curr))
                return
            if opened!=n:
                curr.append("(")
                backtrack(curr,opened+1,close)
                curr.pop()
            if close<opened:
                curr.append(")")
                backtrack(curr,opened,close+1)
                curr.pop()
        backtrack([],0,0)
        return res