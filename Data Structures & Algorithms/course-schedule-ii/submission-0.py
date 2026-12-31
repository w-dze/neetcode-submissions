class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adjacency = {i : [] for i in range(numCourses)}
        for course, prereq in prerequisites:
            adjacency[course].append(prereq)

        path = set()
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
            result.append(course)
            return True
        
        for course in adjacency:
            if not dfs(course):
                return []        
        return result

