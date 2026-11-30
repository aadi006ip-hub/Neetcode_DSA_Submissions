class Solution:
    def productExceptSelf(self, arr: list[int]) -> list[int]:
        n = len(arr)
        res = [1] * n

        # LEFT PREFIX PRODUCT
        left = 1
        for i in range(n):
            res[i] = left
            left = left * arr[i]

        # RIGHT SUFFIX PRODUCT
        right = 1
        for i in range(n - 1, -1, -1):
            res[i] *= right
            right = right * arr[i]

        return res