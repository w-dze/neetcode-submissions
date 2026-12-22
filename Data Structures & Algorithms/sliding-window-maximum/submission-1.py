from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        l = 0
        result = []

        for r in range(len(nums)):
            #remove indices that are outside of the window
            if q and q[0] < l:
                q.popleft()
            #remove smaller elements from the back
            while q and nums[r] > nums[q[-1]]:
                q.pop()
            #add current index 
            q.append(r)
            #check whether the window is full
            if r-l+1 == k:
                #record maximum
                result.append(nums[q[0]])
                # move left pointer forward
                l+=1
        return result