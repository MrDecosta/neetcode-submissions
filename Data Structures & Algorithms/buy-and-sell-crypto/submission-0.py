class Solution:
    def maxProfit(self, arr: List[int]) -> int:
        mxr=[]
        n,mx=len(arr),0
        for i in range(n-1,-1,-1):
            mx=max(mx,arr[i])
            mxr.append(mx)
        mxr.reverse()
        profit=0
        for i in range(n):
            profit=max(profit,mxr[i]-arr[i])
        return profit