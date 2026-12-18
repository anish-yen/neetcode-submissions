class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l = 0
        r = 1
        while r < len(nums):
            if nums[r] != nums[l]:
                l += 1
                nums[l] = nums[r]
            r += 1
        return l + 1
    #instead of doing other way, answer subquestion do i keep element or not
    #condition break- if not, write
    #if keep do something- if same, move r either way and l on a condition
    #while inside a loop just to move forward, try an if instead.
    """
    Your code:   r jumps ahead over a whole run of duplicates (inner while)
Simpler:     r moves one step at a time (for loop)
Ani, ask one question: does the pointer move exactly one step, every time, until the end?

Yes: use for
No: use while

Opposite-end pointers (l and r moving toward each other) always use while, because you don't know which one moves next.
"""