class Solution:
    def firstSearch(self, arr, k):
        # Code Here
        
        low = 0
        high = len(arr) - 1
        
        answer = -1
        
        while low <= high:
            mid = (low + high)//2
            
            if arr[mid] < k:
                low =   mid + 1
            
            elif arr[mid] == k:
                answer = mid
                high = mid - 1
                
            else:
                high = mid - 1
                
        
        if k == arr[answer] and answer != -1:
            return answer
        else:
            return -1