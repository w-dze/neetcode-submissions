class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        subset = []

        def explore(i, total):
            if total == target:
                result.append(subset.copy())
                return
            
            if total > target or i == len(nums):
                return
            
            subset.append(nums[i])
            explore (i, total+nums[i])

            subset.pop()
            explore (i+1, total)
        
        explore(0, 0)
        return result