class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        total=defaultdict(list)
        for i in range(len(strs)):
            st=''.join(sorted(strs[i]))
            total[st].append(strs[i])

        return list(total.values())