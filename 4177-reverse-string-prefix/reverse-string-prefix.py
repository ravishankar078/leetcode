class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        n=len(s)
        a=""
        if k<2:
            return s
        for i in range(n):
            if i<k:
                a+=s[k-i-1]
            else:
                a+=s[i]
        return a
                