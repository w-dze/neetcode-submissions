class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        path = []

        open_count = 0
        close_count = 0

        def explore(open_count, close_count):
            if open_count == close_count == n:
                result.append("".join(path))
                return
            
            if open_count < n:
                path.append("(")
                explore(open_count+1, close_count)
                path.pop()

            if close_count < open_count:
                path.append(")")
                explore(open_count, close_count+1)
                path.pop()
                
        explore(0,0)
        return result