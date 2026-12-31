class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #first build a adjacency list
        adjacency = {i: [] for i in range(numCourses)}
        for course, prereq in prerequisites:
            adjacency[course].append(prereq)
        
        #save the courses that are currently being explored
        path = set()

        #save the courses that are safe to reuse
        completed = set()

        def dfs(course):
            #a cycle has appeared, so false
            if course in path:
                return False
            #safe
            if course in completed:
                return True
            
            #first add to path
            path.add(course)

            #then check all of the prereqs
            for c in adjacency[course]:
                if not dfs(c):
                    return False
            
            #good to add to safe list
            path.remove(course)
            completed.add(course)
            return True
        
        #check all the courses
        for c in adjacency:
            if not dfs(c):
                return False
        return True
