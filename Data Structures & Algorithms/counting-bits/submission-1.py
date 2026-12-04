class Solution:
    def countBits(self, n: int) -> List[int]:
        #&1- tells if last bit1
        #>>1- drops bit see the prev number bit

        output = [0] * (n+1) #0-n
        for i in range(n+1):
            output[i] = output[i>>1] + (i&1)
        return output