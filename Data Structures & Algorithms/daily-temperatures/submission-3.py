class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        res = [0] * len(temperatures)
        stack = [] #position for days way, stores cooler days
        #diff of new temp and temp is days to wait

        for day, temp in enumerate(temperatures):
            #compare todays temp with top of stack days temp
            while stack and temp > temperatures[stack[-1]]:
                prev= stack.pop()
                wait = day - prev
                res[prev] = wait
            stack.append(day)
        return res

    #key intuition, append all days -start with cooler days, if warmer day pop, compare and update res at that index?