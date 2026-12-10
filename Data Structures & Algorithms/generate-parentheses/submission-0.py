class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        #choices: all parantehsis n pairs
        #constraints- need to be valid paranthesis
        #base case if length n *2 return
        #  #back track step: add number - recurse- pop last number added
        #do i need hashmap matching to ensure valid paranthesis or no
        res = []
        def backtrack(path, start):

            if len(path) == n*2:
                res.append(path)

            
            if open_count>close_count:
                path.append(")")
            if open_count<=n:
                path.append("(")
            backtrack(path, start)