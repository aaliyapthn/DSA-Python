def find_peak(A):
    low = 0
    high = len(A) - 1

    while low < high:
        mid = (low + high) // 2

        if A[mid] < A[mid + 1]:
            low = mid + 1
        else:
            high = mid

    return low

A = [1, 2, 3 ,4,5,6,7,8,1,0]
peak_index = find_peak(A)
print(peak_index, A[peak_index])
 