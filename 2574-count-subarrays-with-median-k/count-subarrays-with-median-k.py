class Solution(object):
    def countSubarrays(self, nums, k):
        from collections import defaultdict

        idx = nums.index(k)
        freq = defaultdict(int)
        freq[0] = 1

        balance = 0

        # Traverse left side
        for i in range(idx - 1, -1, -1):
            if nums[i] > k:
                balance += 1
            else:
                balance -= 1

            freq[balance] += 1

        balance = 0
        cnt = 0

        # Traverse right side, including k
        for i in range(idx, len(nums)):
            if nums[i] > k:
                balance += 1
            elif nums[i] < k:
                balance -= 1

            cnt += freq[-balance]
            cnt += freq[1 - balance]

        return cnt
        # cnt = 0 
        # n = len(nums)
        # for i in range(n):
        #     for j in range(i,n):
        #         subb = nums[i:j+1]
        #         subb.sort()
        #         t = len(subb)
        #         if t % 2 == 0:
        #             med_idx = (t//2)-1 
        #         else:
        #             med_idx = (t//2) 
        #         med = subb[med_idx]
        #         if med == k:
        #             cnt += 1 
        # return cnt
        