class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        n,mx,l,freq=len(s),0,0,defaultdict(int)
        for r in range(n):
            freq[s[r]]+=1
            while l<r and freq[s[r]]>1:
                freq[s[l]]-=1
                l+=1
            mx=max(mx,r-l+1)
        return mx