class Solution:
    def twoSum(self, arr: List[int], target: int) -> List[int]:
        l,r=0,len(arr)-1
        while(l<r and arr[r]+arr[l]!=target):
            if arr[r]+arr[l]>target:
                r-=1
            elif arr[r]+arr[l]<target:
                l+=1
        return [l+1,r+1]