class Solution(object):
    def reverseBits(self, n):
        ans = 0

        for i in range(32):
            bit = (n >> i) & 1
            ans = ans | (bit << (31 - i))

        return ans
        