class Solution:
    def trap(self ,hs: List[int]) -> int:
        total=0
        n=len(hs)
        if n<3:
            return 0
        l,r=1,n-2
        lm,rm=max(hs[0],hs[1]),max(hs[n-1],hs[n-2])
        while(l<=r):
            if lm<=rm:
                total+=lm-hs[l]
                l+=1
                lm=max(lm,hs[l])
            else:
                total+=rm-hs[r]
                r-=1
                rm=max(rm,hs[r])
        return total