class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        #choices: all nums and return all subsets
        #constraints, solution cannot have duplicates
        #base case if path = len(nums)
        #back track step: add number - recurse- pop last number added

        res = []

        def backtrack(path, start):
            res.append(path.copy())
            if start == len(nums):
                return 
            
            for i in range(start, len(nums)):

                if i != start and nums[i] == nums[i - 1]:
                    continue

                path.append(nums[i])
                backtrack(path, i+1)
                path.pop()
        nums.sort()
        backtrack([],0)
        return res