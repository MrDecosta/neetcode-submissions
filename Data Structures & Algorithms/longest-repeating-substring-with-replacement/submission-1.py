class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n=len(s)
        l,mx=0,0
        freq=defaultdict(int)
        for r in range(n):
            freq[s[r]]+=1

            while r-l+1-max(freq.values())>k:
                freq[s[l]]-=1
                l+=1
            mx=max(mx,r-l+1)
        return mx