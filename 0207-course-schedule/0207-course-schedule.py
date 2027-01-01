from collections import defaultdict

class Solution(object):
    def canFinish(self, numCourses, prerequisites):

        g = defaultdict(list)

        for a, b in prerequisites:
            g[a].append(b)

        unvisited = 0
        visiting = 1
        visited = 2

        state = [unvisited] * numCourses

        def dfs(node):

            if state[node] == visited:
                return True

            elif state[node] == visiting:
                return False

            state[node] = visiting

            for i in g[node]:
                if not dfs(i):
                    return False

            state[node] = visited
            return True

        for i in range(numCourses):
            if not dfs(i):
                return False

        return True