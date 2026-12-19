class Solution:
    def primeFactors(self, n):
       #code here 
        pfactors = []
       
       
        i = 2
        while (i * i) <= n:
            if n%i == 0:
                while n%i == 0:
                    pfactors.append(i)
                    n = n //i
            i += 1
            
                   
                   
        if n != 1:
            pfactors.append(n)
            
        return pfactors
            