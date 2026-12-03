class Solution(object):
    def change(self, amount, coins):
        n = len(coins)
        dp = [[-1] * (amount + 1) for _ in range(n)]
        def coin(ind,amt):
            if amt == amount:
                return 1
            if amt > amount or ind >= n:
                return 0 
            if dp[ind][amt] != -1:
                return dp[ind][amt]
            take = coin(ind,amt+coins[ind])
            nottake = coin(ind+1,amt)
            dp[ind][amt] = take+nottake 
            return dp[ind][amt]
        return coin(0,0)
        