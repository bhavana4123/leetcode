class Solution(object):
    def countSubarrays(self, nums, minK, maxK):
        n = len(nums)
        idx1 = -1 
        idx2 = -1 
        invalid = -1 
        cnt = 0 
        for i in range(n):
            if nums[i] == minK:
                idx1 = i
            if nums[i] == maxK:
                idx2 = i
            if nums[i] < minK or nums[i] > maxK:
                invalid = i
            cnt += max(0,min(idx1,idx2)-invalid)
        return cnt
        