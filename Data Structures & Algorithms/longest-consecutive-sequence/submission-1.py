class Solution:
    def longestConsecutive(self, arr: List[int]) -> int:
        if len(arr)==0:
            return 0
        arr.sort()
        curr,mx=1,1
        for i in range(1,len(arr)):
            if arr[i]==arr[i-1]:
                pass
            elif arr[i]==arr[i-1]+1:
                curr+=1
            else:
                curr=1
            mx=max(mx,curr)
        return mx