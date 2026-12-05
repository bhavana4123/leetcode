class Solution(object):
    def numSquares(self, n):
        from math import sqrt
        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        squares = []
        for i in range(1, int(sqrt(n)) + 1):
            squares.append(i * i)

        for i in range(1, n + 1):
            for s in squares:
                if s > i:
                    break

                dp[i] = min(dp[i], dp[i-s] + 1)

        return dp[n]