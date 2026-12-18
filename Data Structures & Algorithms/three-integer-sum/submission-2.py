class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        negs=[i for i in nums if i<0]
        poss=[i for i in nums if i>=0]
        s=set()
        for i in range(len(negs)):
            freq=Counter(nums)
            freq[negs[i]]-=1
            for j in range(len(poss)):
                freq[poss[j]]-=1
                if freq[-(negs[i]+poss[j])]>0:
                    s.add(tuple(sorted((negs[i],-(negs[i]+poss[j]),poss[j]))))
        if nums.count(0)>=3:
            s.add((0,0,0))
        s=list(s)
        s=[list(i) for i in s]
        return s