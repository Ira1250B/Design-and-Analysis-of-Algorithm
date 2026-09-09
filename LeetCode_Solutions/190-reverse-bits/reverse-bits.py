class Solution(object):
    def reverseBits(self, n):
        """
        :type n: int
        :rtype: int
        """
        binary=[]
        result=0
        for i in range(32):
            binary.append(n%2)
            n=n//2
        for i in range(32):
            result=result+(binary[i]*(2**(31-i)))
        return result
        
        

       

        