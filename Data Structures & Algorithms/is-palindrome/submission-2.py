class Solution:
    def isPalindrome(self, s: str) -> bool:
        arr=[i.lower() for i in s if i.isalpha() or i.isnumeric()]
        return arr==arr[::-1]