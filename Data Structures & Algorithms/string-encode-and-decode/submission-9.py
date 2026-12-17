class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs==[]:
            return "-1"
        return "#*#".join(strs)
    def decode(self, s: str) -> List[str]:
        if s=="-1":
            return []
        return s.split("#*#")