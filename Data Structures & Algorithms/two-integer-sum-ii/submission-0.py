class Solution:
    def twoSum(self, arr: List[int], target: int) -> List[int]:
        l,r=0,len(arr)-1
        while(l<r and arr[r]+arr[l]!=target):
            sm=arr[r]+arr[l]
            if sm>target:
                r-=1
            elif sm<target:
                l+=1
        return [l+1,r+1]