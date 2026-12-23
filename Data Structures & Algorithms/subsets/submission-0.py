class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []

        def explore(i):
            if i == len(nums):
                #python reference/pointer thingy
                result.append(subset.copy())
                return 

            subset.append(nums[i])
            explore(i+1)

            subset.pop()
            explore(i+1)
        
        explore(0)
        return result