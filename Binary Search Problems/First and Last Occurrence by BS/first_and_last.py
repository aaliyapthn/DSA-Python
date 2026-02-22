def find_first_and_last(A, T):
    #first occurrence
    low = 0
    high = len(A)- 1 
    first = -1
    while low <= high:
        mid = (low + high) // 2
        if A[mid] == T:
            first = mid
            high = mid - 1
        elif A[mid] < T:
            low = mid + 1
        else:
            high = mid - 1

    #last occurrence
    low = 0
    high = len(A)- 1
    last = -1
    while low <= high:
        mid = (low + high) // 2
        if A[mid] == T:
            last = mid
            low = mid + 1
        elif A[mid] < T:
            low = mid + 1
        else:
            high = mid - 1

    return first, last  
A = [1, 3, 4, 5, 7, 7, 7, 9, 9]
T = 9

first_idx, last_idx = find_first_and_last(A, T)
print(first_idx, last_idx)