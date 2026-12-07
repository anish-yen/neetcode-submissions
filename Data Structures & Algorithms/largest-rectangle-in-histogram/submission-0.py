class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        stack = []  # (leftmost index, height)

        for i, h in enumerate(heights):
            start = i

            while stack and stack[-1][1] > h:  #once reach lower bar calc all prev areas
                index, height = stack.pop()
                maxArea = max(maxArea, height * (i - index))# lokk at prev indeces
                start = index #keep track of starts as pop

            stack.append((start, h)) #if increasing skip

        for i, h in stack: #after reach end of stack- compute elements area after go backwards check the others unaccounted
            maxArea = max(maxArea, h * (len(heights) - i)) #from end of histogram to lengths

        return maxArea