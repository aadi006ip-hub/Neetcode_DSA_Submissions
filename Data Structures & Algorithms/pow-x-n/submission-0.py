class Solution:
    def myPow(self, x: float, n: int) -> float:
        # HANDLE NEGATIVE EXPONENT
        if n < 0:
            x = 1 / x
            n = -n

        res = 1.0
        curr_product = x

        while n > 0:
            # IF N IS ODD MULTIPLY THE CURR PRODUCT INTO THE RESULT
            if n % 2 == 1:
                res *= curr_product
            # SQUARE THE BASE AND HALVE THE EXPONENT 
            curr_product *= curr_product
            n //= 2

        return res