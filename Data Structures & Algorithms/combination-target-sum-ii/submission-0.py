class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        #this is necessary in order for when we are checking for duplicates
        candidates.sort()

        result = []
        subset = []

        def explore(i, total):
            if total == target:
                result.append(subset.copy())
                return
            
            if total > target or i == len(candidates):
                return
            
            subset.append(candidates[i])
            explore(i+1, candidates[i]+total)

            subset.pop()
            while i + 1 < len(candidates) and candidates[i] == candidates[i+1]:
                i+=1
            explore(i+1, total)
        
        explore(0, 0)
        return result