class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []

        #ALWAYS REMEMBER TO SORT WHEN DEALING WITH DUPLICATES
        nums.sort()

        def explore(i):
            if i == len(nums):
                result.append(subset.copy())
                return
            
            subset.append(nums[i])
            explore(i+1)
            subset.pop()
            
            while i+1 < len(nums) and nums[i] == nums[i+1]:
                i+=1
            explore(i+1)
        
        explore(0)
        return result