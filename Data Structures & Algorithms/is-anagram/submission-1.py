class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a,b=[0]*26,[0]*26
        for i in s:
            a[ord(i)-97]+=1
        for i in t:
            b[ord(i)-97]+=1
        for i in range(26):
            if a[i]!=b[i]:
                return False
        return True