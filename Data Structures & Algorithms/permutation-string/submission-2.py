class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        temp=Counter(s1)
        cnt=0
        l=0
        for i in s2:
            temp[i]-=1
            while temp[i]<0:
                temp[s2[l]]+=1
                l+=1
            if temp[i]==0:
                del temp[i]
            if not temp:
                return True
            
            
            
        return False