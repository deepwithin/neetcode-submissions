class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # we need to make an adjacency list
        # course -> list of prereqs
        order = set()
        output = []
        pre_map = {}
        for i in range(numCourses):
            pre_map[i] = []

        for pair in prerequisites:
            pre_map[pair[0]].append(pair[1])

        # we will recursively invsetigate each prereq all the way to the
        # bottom to the course which doesn't have any prereq

        visit_set = set()  # need this for cycle detection

        def dfs(course):
            # we need to first handle the base case
            if course in visit_set:  # cycle
                return False

            if not pre_map[course]:  # base course
                if course not in order:
                    output.append(course)
                order.add(course)
                return True

            # add after base case so that another branch reaching for base case
            # doesn't consider it seen
            visit_set.add(course)

            # when prereqs are non empty
            for prereq in pre_map[course]:
                res = dfs(prereq)
                if not res:
                    return False

            if course not in order:
                output.append(course)
            order.add(course)

            visit_set.remove(course)
            pre_map[course] = []

            return True

        for i in range(numCourses):
            visit_set = set()
            if not dfs(i):
                return []

        return output


