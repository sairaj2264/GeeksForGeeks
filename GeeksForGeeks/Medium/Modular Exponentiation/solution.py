class Solution:
	def powMod(self, x, n, M):
		# code here
		
		ans = 1
		
		while n > 0:
		    if n %2 == 0:
		        x = (x * x) % M
		        n = n/2
            
            else:
                ans = (ans * x) %M
                n = n - 1
                
        
        return ans % M
                
		        