class Solution:
    def trap(self ,hs: List[int]) -> int:
        total=0
        n=len(hs)
        lm=[]
        rm=[]
        mx1,mx2=0,0
        for i in range(n):
            mx1=max(mx1,hs[i])
            mx2=max(mx2,hs[n-i-1])
            lm.append(mx1)
            rm.append(mx2)
        rm.reverse()
        for i in range(1,n):
            total+=max(min(lm[i],rm[i])-hs[i],0)
        return total