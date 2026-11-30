class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        res = []
        q = deque()

        for i in range(n):
            # REMOVE INDICES THAT ARE OUT OF THE CURR WINDOW BOUNDS
            if q and q[0] < i - k + 1:
                q.popleft()
            #  REMOVE SMALLER ELEMENTS FROM BACK OF THE QUEUE
            while q and nums[q[-1]] < nums[i]:
                q.pop()
            # ADD CURR ELEMENT'S INDEX
            q.append(i)
            # APPEND MAX ELEM TO RES ONCE THE FIRST WINDOW IS COMPLETE
            if i >= k - 1:
                res.append(nums[q[0]])

        return res


