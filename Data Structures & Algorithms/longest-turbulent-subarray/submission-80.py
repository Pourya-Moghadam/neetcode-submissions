class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        res = 1
        r, l = 1, 0
        prev = ""
        
        while r < len(arr):
            if prev != "<" and arr[r - 1] < arr[r]:
                prev = "<"
                res = max(res, r - l + 1)
                r += 1

            elif arr[r - 1] > arr[r] and prev != ">":
                prev = ">"
                res = max(res, r - l + 1)
                r += 1

            else:
                if arr[r - 1] == arr[r]:
                    l = r
                    r += 1
                    
                else:
                    l = r - 1
                
                prev = ""

        return res

