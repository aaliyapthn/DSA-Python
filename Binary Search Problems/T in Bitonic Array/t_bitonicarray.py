def find_peak(A):
    low, high = 0, len(A) - 1
    while low < high:
        mid = (low + high) // 2
        if A[mid] < A[mid + 1]:
            low = mid + 1
        else:
            high = mid
    return low


def binary_search_inc(A, low, high, T):
    while low <= high:
        mid = (low + high) // 2
        if A[mid] == T:
            return mid
        elif A[mid] < T:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def binary_search_dec(A, low, high, T):
    while low <= high:
        mid = (low + high) // 2
        if A[mid] == T:
            return mid
        elif A[mid] > T:
            low = mid + 1
        else:
            high = mid - 1
    return -1

A = [1, 2, 3 , 4 ,5 ]
T = 4

peak = find_peak(A)

if A[peak] == T:
    print(peak)
else:
    idx = binary_search_inc(A, 0, peak - 1, T)
    if idx != -1:
        print(idx)
    else:
        print(binary_search_dec(A, peak + 1, len(A) - 1, T))