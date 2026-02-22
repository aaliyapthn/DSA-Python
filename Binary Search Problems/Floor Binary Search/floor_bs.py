def fbs(arr,T):
        low = 0
        high  = len(arr) - 1
        ans = -1
        
        while low <= high :
            mid = (low + high)//2
            if arr[mid] == T:
                return mid
            elif arr[mid] < T :
                ans = mid
                low = mid + 1
            else :
                high = mid - 1
        return ans
arr = [1 , 3 , 4 , 5 , 7 , 9 , 9 ]
T= 8

idx = fbs(arr,T)
print(idx)