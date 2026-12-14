from typing import List
class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        
        #3 diff numbers cant show u pmore than n tiems

        #cross group 3 numbers, 2 candidates one vote, candidates one of them have to be greater than 
        # counts n/3

        #more than n/k means at most k-1 elements- frfrequency threshold constant
        #more than 1/3 at most 1

        #array frequency- ask how many could possibly qualify- voting
        #k most frequent - heap bucket
        # passes a threshold vs ranks in top k




        cand1 = cand2 = None
        count1 = count2 = 0

        for num in nums:
            if num == cand1:
                count1 += 1
            elif num == cand2:
                count2 += 1
            elif count1 == 0:
                cand1, count1 = num, 1
            elif count2 == 0:
                cand2, count2 = num, 1
            else:
                # Cancel one occurrence of each of three distinct values.
                count1 -= 1
                count2 -= 1

        # Verify the candidates using their actual frequencies.
        res = []
        for cand in (cand1, cand2):
            if cand is not None and nums.count(cand) > len(nums) // 3:
                res.append(cand)

        return res

