def bs(arr,n):
    lb = 0
    ub = len(arr) - 1
    
    while lb <= ub :
        mid = (lb + ub)//2
        if arr[mid] == n:
            return mid
        elif n < arr[mid]:
            ub = mid - 1
        elif n > arr[mid]:
            lb = mid + 1
        elif n == arr[mid]:
            lb += 1
    return -1 
arr = [2 , 3 , 4 , 6 , 8 , 10 , 12]
n = 6

print(bs(arr,n))