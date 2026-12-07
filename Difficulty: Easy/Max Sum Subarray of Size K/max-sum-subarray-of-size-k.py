class Solution:
    def maxSubarraySum(self, arr, k):
        # code here 
        summ = 0
        
        maxx = 0
        i = 0
        while i < k:
            element = arr[i]
            summ += element
            i+=1
        
        maxx = max(maxx, summ)
        
        j = i
        i = 0
        
        while j < len(arr):
            summ -= arr[i]
            summ += arr[j]
            i += 1
            j += 1
            maxx = max(maxx, summ)
            
        return maxx
        
        