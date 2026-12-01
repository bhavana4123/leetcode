class Solution(object):
    def rob(self, nums):
        n = len(nums)
        if n==1:
            return nums[0]
        dp1 = [-1]*(n) 
        dp2 = [-1]*n
        def house(ind,end,dp):
            if ind > end:
                return 0 
            if dp[ind] != -1:
                return dp[ind]
            take = nums[ind] + house(ind+2,end,dp)
            nottake = house(ind+1,end,dp)
            dp[ind] = max(take,nottake)
            return dp[ind]
        return max(house(0,n-2,dp1),house(1,n-1,dp2))