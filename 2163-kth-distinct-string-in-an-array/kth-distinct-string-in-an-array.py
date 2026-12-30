class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        b=[]
        for i in arr:
            if arr.count(i)==1:
                b.append(i)
        if len(b)<k:
            return ""
        return b[k-1]
        