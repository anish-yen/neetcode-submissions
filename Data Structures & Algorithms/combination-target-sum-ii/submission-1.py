class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        #choices: all nums in nums- unleited times
        #constraints, nique combinations no duplicate, can only use ponce
        #base case if path sum = target save, else stop if it exceeds target
        #back track step: add number - recurse- pop last number added

        res = []

        # FIX: Use one helper, with start as its parameter.
        def dfs(start, path, remaining):
            if remaining == 0:
                res.append(path.copy())  # FIX: Call copy().
                return  # FIX: Stop once the target is reached.

            for i in range(start, len(candidates)):
                if remaining - candidates[i] < 0:   # avoid results exceeding target
                    break
                # FIX: Compare with the previous value in candidates.
                elif i != start and candidates[i] == candidates[i - 1]:
                    continue #skip duplicates already did that path?
                path.append(candidates[i])
                dfs(i+1, path, remaining - candidates[i]) # dont repeat elements by shifiting i part later
                path.pop()

        candidates.sort()
        dfs(0, [], target)
        return res  # FIX: Return the list that dfs fills.

        # Two sets
# - Track used indices and store finished answers as sorted tuples.
# - Duplicate branches still run before the answer set filters them out.
# - Time: O(n * log n * 2^n). Extra space: O(n + K * n).

# Sort + skip duplicates
# - Sort once and recurse with i + 1 so each index is used once.
# - Skip equal choices at the same depth: i > start and a[i] == a[i - 1].
# - Time: O(n * 2^n). Extra space: O(n).

# n = input length, K = number of unique answers.
# Time bounds assume sum(path). Extra space excludes the output.