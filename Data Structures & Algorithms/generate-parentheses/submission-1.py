class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        #choices: all parantehsis n pairs
        #constraints- need to be valid paranthesis
        #base case if length n *2 return
        #  #back track step: add number - recurse- pop last number added
        #do i need hashmap matching to ensure valid paranthesis or no
        res = []

        def backtrack(path, open_count, close_count):
            if len(path) == 2 * n:
                res.append(path)
                return #return none bubble back up after adding path

            if open_count < n:
                backtrack(path + "(", open_count + 1, close_count)

            if close_count < open_count:
                backtrack(path + ")", open_count, close_count + 1)
            return None  # Same as reaching the end, call js finished bubble up, return none

        backtrack("", 0, 0)
        return res