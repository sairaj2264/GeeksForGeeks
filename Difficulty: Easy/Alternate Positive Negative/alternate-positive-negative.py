class Solution:
    def rearrange(self, arr):
        # code here
        p = []
        n = []
        
        for i in arr:
            if i >= 0:
                p.append(i)
            else:
                n.append(i)
                
        i = 0
        j = 0
        
        f = True
        ans = []
        while i < len(p) and j < len(n):
            if f == True:
                ans.append(p[i])
                f = False
                i+=1
                continue
            else:
                ans.append(n[j])
                f = True
                j += 1
                continue
                
        while i < len(p):
            ans.append(p[i])
            i += 1
            
        while j < len(n):
            ans.append(n[j])
            j += 1
        for i in range (0, len(ans)):
            arr[i] = ans[i]
                    
            