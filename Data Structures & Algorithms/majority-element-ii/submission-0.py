class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n = len(nums)
        if not nums:
            return []

        count1, count2 = 0, 0
        cand1, cand2 = None, None

        for num in nums:
            if num == cand1:
                count1 += 1
            elif num == cand2:
                count2 += 1
            elif count1 == 0:
                cand1 = num
                count1 = 1
            elif count2 == 0:
                cand2 = num
                count2 = 1
            else:
                count1 -= 1
                count2 -= 1

        res = []
        ans = n // 3
        for c in (cand1, cand2):
            if c is not None and nums.count(c) > ans:
                res.append(c)

        return res
