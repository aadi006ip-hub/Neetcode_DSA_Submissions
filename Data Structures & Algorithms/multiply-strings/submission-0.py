class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        m = len(num1)
        n = len(num2)

        if num1 == '0' or num2 == '0':
            return '0'

        res = [0] * (m + n)

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                digit_prod = (ord(num1[i]) - ord('0')) * (ord(num2[j]) - ord('0'))
                p1 = i + j
                p2 = i + j + 1

                total_sum = digit_prod + res[p2]
                res[p2] = total_sum % 10
                res[p1] += total_sum // 10

        start_idx = 0
        while start_idx < len(res) and res[start_idx] == 0:
            start_idx += 1

        return "".join(str(digit) for digit in res[start_idx:])