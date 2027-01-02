class Solution:
    def partition(self, s: str) -> List[List[str]]:
        # i think i would need a check palindrome thingy
        # substring == substring[::-1]
        
        result = []

        # and then just try splitting at every gap (backtrack)
        path = []
        def dfs(start):
            if start == len(s):
                result.append(path.copy())
                return
            
            for end in range(start+1, len(s)+1):
                substring = s[start:end]
                if substring == substring[::-1]:
                    path.append(substring)
                    dfs(end)
                    path.pop()
        
        dfs(0)
        return result