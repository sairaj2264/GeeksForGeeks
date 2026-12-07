class Solution:
    def findEquilibrium(self, arr):
        # code here
    
        prefix = []
        suffix = []
        
        summ = 0
        
        for i in arr:
            summ += i
            prefix.append(summ)
            
        summ = 0
        
        for i in range(len(arr) - 1, -1, -1):
            summ += arr[i]
            suffix.append(summ)
            
        suffix = suffix[::-1]
        
        answer = -1
        for i in range(1, len(arr)-1):
            if prefix[i-1] == suffix[i+1]:
                answer = i
                break
        
        return answer
        # print(prefix)
        # print(suffix)
