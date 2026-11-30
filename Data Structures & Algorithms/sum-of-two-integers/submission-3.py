class Solution:
    def getSum(self, a: int, b: int) -> int:
        # HANDLE 32 BIT INTEGER IN PYTHON USING MASK
        mask = 0xffffffff

        while b & mask:
            carry = (a & b) << 1
            # KEEP a WITHIN 32 BIT BOUNDS
            a = (a ^ b) & mask 
            # KEEP b WITHIN 32 BIT BOUNDS
            b = carry & mask
        return a if a <= 0x7fffffff else ~(a ^ mask)