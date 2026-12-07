class Solution(object):
    def numDecodings(self, s):
        if not s or s[0] == "0":
            return 0

        dp = [-1] * len(s)

        def decode(i):
            if i == len(s):
                return 1

            if s[i] == "0":
                return 0

            if dp[i] != -1:
                return dp[i]

            take1 = decode(i+1)

            take2 = 0
            if i+1 < len(s) and 10 <= int(s[i:i+2]) <= 26:
                take2 = decode(i+2)

            dp[i] = take1 + take2
            return dp[i]

        return decode(0)
        