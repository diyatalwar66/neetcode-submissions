class Solution:
    def isPalindrome(self, s: str) -> bool:
        newS = ("".join(ch for ch in s if ch.isalnum())).lower()
        i = 0
        j = len(newS)-1

        while i <= j:
            if newS[i] != newS[j] :
                return False
            i += 1
            j -= 1

        return True


        