class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n=len(s)
        l,mx=0,0
        freq=defaultdict(int)
        cnt=0
        for r in range(n):
            freq[s[r]]+=1
            cnt=max(cnt,freq[s[r]])
            while r-l+1-cnt>k:
                freq[s[l]]-=1
                l+=1
            mx=max(mx,r-l+1)
        return mx