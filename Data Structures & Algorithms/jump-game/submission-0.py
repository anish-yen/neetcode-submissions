class Solution:
    def canJump(self, nums: List[int]) -> bool:
        best = 0
        for i in range(len(nums)):
            if i<= best:
                best = max(best, i+nums[i])
            else:
                return False
        return True

        #greedy, use a running farthest reach
        #check if index within that range
        #if not not reachale return false
        # index + nums[i] (how far reacha dn thats jump)