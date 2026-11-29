class Solution:
    def productExceptSelf(self, arr):
        # code here
        product = 1
        zero_count = 0
        for i in range(0 , len(arr)):
            if arr[i] == 0:
                zero_count += 1
                continue
            product *= arr[i]
        
        res = []
        
        for i in range(0 , len(arr)):
            
            if zero_count == 0:
                temp = product//arr[i]
                res.append(temp)
                
            elif zero_count == 1:
                if arr[i] == 0:
                    res.append(product)
                else:
                    res.append(0)
                
            else:
                res.append(0)
                
            
        return res