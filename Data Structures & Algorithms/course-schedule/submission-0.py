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
            if course in path:
                return False
            if course in completed:
                return True
            
            path.add(course)
            for c in adjacency[course]:
                if not dfs(c):
                    return False
            
            path.remove(course)
            completed.add(course)
            return True
        
        for c in adjacency:
            if not dfs(c):
                return False
        return True
