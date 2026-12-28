class Solution:
    def minWindow(self, s: str, t: str) -> str:
        freq=Counter(t)
        n=len(s)
        cnt=len(t)
        l,mn,best_l,best_r=0,10**8,-1,-1
        for r in range(n):
            if freq[s[r]]>0:
                cnt-=1
            freq[s[r]]-=1
            while cnt==0:
                if mn>r-l+1:
                        mn=r-l+1
                        best_l=l
                        best_r=r
                freq[s[l]]+=1
                if freq[s[l]]>0:
                    cnt+=1
                l+=1
        if best_r==-1 and best_l==-1:
            return "" 
        return s[best_l:best_r+1]