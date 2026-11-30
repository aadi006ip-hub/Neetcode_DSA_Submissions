class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xffffffff

        while b & mask:
            carry = (a & b) << 1
            a = (a ^ b) & mask
            b = carry & mask

        return a if a <= 0x7fffffff else ~(a ^ mask)