class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        #cur index read, 
        #fast slow pointer- i
        # 2 steps to repeat same move, find a loop or middle of linked list
        #instead of hashset use less space/time
        #if u suspect sycle- duplicate appears at cycel

        # 0, 1, 2, 3, 4
        # [1,2,3,2,2] #index 3

        slow, fast = 0,0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break 
        #find where the pointers same- meet prove in a loop, in cycle
        
        slow = 0
        while slow!= fast:
            slow = nums[slow]
            fast= nums[fast]
        return fast
            #find duplicate by resetting slow and  find a entrance to loop
            #fast stuck in cycle so where eventually meet is the dupe val vals r the pointer

        