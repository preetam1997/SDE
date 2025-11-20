
def helper(arr, i, n, k):
    if (i == n): return 0
    mx = float('-inf')
    len = 0
    maxi = float('-inf')
    for j in range(i, i+k):
        if j < n:
            len += 1
            mx = max(mx, arr[j])
            sum_ = len*mx + helper(arr, j+1, n, k)
            maxi = max(maxi, sum_)
    return maxi

def maxSumAfterPartitioning(arr, k):
    n = len(arr)
    return helper(arr, 0, n, k)

print(maxSumAfterPartitioning([1,15,7,9,2,5,10], 3))