class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        
        #sort, 2 ptrs on opposite ends, condition, if weights <=limit

        #heaviest and light pointer exceed- move right, if fit pair move both pointers

        #counter for bounts, on loop iteration

        people.sort()

        #1,2,2,3,3, 

        l,r = 0, len(people)-1
        count=0

        while l<r:

            if people[r] + people[l] > limit:
                r-=1
                count+=1
            else:
                l+=1
                r-=1
                count+=1
        if l==r:
            count+=1
        return count

