class Solution:
    def duplicateZeros(self, arr: list[int]) -> None:
        """
        Do not return anything, modify arr in-place instead.
        """
        b=[]
        a=len(arr)
        for i in range(a):
            if arr[i]==0:
                b.append(arr[i])
            b.append(arr[i]) 
        for i in range(a):
            arr[i]=b[i]
        
            