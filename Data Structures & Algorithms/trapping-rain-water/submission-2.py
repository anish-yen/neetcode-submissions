class Solution:
    def trap(self, height: List[int]) -> int:

        #shorter of left and right walls
        #small wall height - bar bar height there

        left= [0] * len(height)

        right = [0] * len(height)

        tallest = 0
        for i in range(len(height)):
            tallest =max(tallest, height[i])
            left[i] = tallest
        
        tallest = 0
        for j in range(len(height)-1, -1, -1):
            tallest =max(tallest, height[j])
            right[j]=tallest
        
        total = 0
        for i in range(len(height)):
            total += min(left[i], right[i]) - height[i]
        return total


#find the max height left prefix max height right prefix- 
# loop again, at each index, find the min of left and right and subtract by bar height, thats amt of water at that index

"""" optimal

class Solution:
    def trap(self, height: list[int]) -> int:
        if not height:
            return 0

        left = 0
        right = len(height) - 1
        left_max = height[left]
        right_max = height[right]
        total = 0

        while left < right:
            if left_max <= right_max:
                total += left_max - height[left]
                left += 1
                left_max = max(left_max, height[left])
            else:
                total += right_max - height[right]
                right -= 1
                right_max = max(right_max, height[right])

        return total
        
#shorter ptr
"""