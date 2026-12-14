class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        # Push 2s to the right end.
        # If it's a 0, swap it to the left end.
        # If it's a 1, leave it for now and keep scanning.

        l, r = 0, len(nums) - 1
        i = 0  # Scan from left to right.

        while i <= r:
            if nums[i] == 0:
                temp = nums[l]  # Swap left.
                nums[l] = nums[i]
                nums[i] = temp
                l += 1  # The spot on the left is set.
                i += 1

            elif nums[i] == 2:
                temp = nums[r]  # Swapping right brings in an unchecked value.
                nums[r] = nums[i]
                nums[i] = temp
                r -= 1  # The spot on the right is set. Leave i here to recheck.

            else:
                i += 1  # Leave the 1 and keep scanning.