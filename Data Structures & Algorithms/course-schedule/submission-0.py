class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        for dest, src in prerequisites:
            adj[src].append(dest)
            indegree[dest] += 1

        queue = deque([i for i in range(numCourses) if indegree[i] == 0])

        cnt = 0
        while queue:
            course =  queue.popleft()
            cnt += 1
            for nbr in adj[course]:
                indegree[nbr] -= 1

                if indegree[nbr] == 0:
                    queue.append(nbr)

        return cnt == numCourses