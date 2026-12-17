class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        total=defaultdict(list)
        for i in range(len(strs)):
            freq=frozenset(Counter(strs[i]).items())
            total[freq].append(strs[i])
        arr=[]
        for k,v in total.items():
            arr.append(v)

        return arr