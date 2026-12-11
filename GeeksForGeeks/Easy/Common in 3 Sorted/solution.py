class Solution:
    def commonElements(self, a, b, c):
        # code here
        s1 = set()
        s2 = set()
        s3 = set()
        
        for i in a:
            s1.add(i)
        
        for i in b:
            s2.add(i)
            
        for i in c:
            s3.add(i)
            
        hm = {}
        
        for i in s1:
            hm[i] = hm.get(i, 0) + 1
        
        for i in s2:
            hm[i] = hm.get(i, 0) + 1
        
        for i in s3:
            hm[i] = hm.get(i, 0) + 1
            
        answer = []
        
        for key in hm:
            if hm[key] == 3:
                answer.append(key)
        
        answer.sort()
        return answer