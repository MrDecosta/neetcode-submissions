class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total=1
        a=0
        for i in range(len(nums)):
            if nums[i]==0:
                a+=1
            else:    
                total*=nums[i]
        for i in range(len(nums)):
            if a>0:
                if nums[i]!=0:
                    nums[i]=0
                else:
                    if a==1:
                        nums[i]=total
                    else:
                        nums[i]=0
            else:
                nums[i]=total//nums[i]
        return nums