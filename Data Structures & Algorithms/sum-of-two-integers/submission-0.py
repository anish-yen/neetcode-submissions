class Solution:
    def getSum(self, a: int, b: int) -> int:
        
        #xor bits to add without carrying

        # 100
        # 111
        # ---
        # 1011

        #if both are 1 theres a carry
        #  5 is 101
        # << shift left put 0 in right
        #>> drop last bit shift right
        mask = 0xFFFFFFFF  # Keep only the lowest 32 bits.
        a &= mask
        b &= mask

        while b:
            carry = ((a & b) << 1) & mask
            a = a ^ b
            b = carry

        if a & 0x80000000:
            return ~(a ^ mask)  # Convert back to a negative Python integer.

        return a