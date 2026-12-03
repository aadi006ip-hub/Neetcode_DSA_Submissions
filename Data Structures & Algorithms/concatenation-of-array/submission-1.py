class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        res = []

        # INNER LOGIC RUNS 2 TIMES HENCE RANGE 2
        for i in range(2):
            for num in nums:
                res.append(num)
        return res