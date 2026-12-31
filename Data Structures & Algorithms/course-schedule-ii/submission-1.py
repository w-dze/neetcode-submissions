class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        #initialize an empty adjacency list
        adjacency = {i : [] for i in range(numCourses)}
        #add all the prereqs for the courses
        for course, prereq in prerequisites:
            adjacency[course].append(prereq)

        #keep track of current courses being explored
        path = set()
        #keep track of courses that are safe to reuse
        completed = set()

        result = []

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
            #only now is good to add the course to result
            result.append(course)
            return True
        
        for course in adjacency:
            if not dfs(course):
                return []        
        return result

