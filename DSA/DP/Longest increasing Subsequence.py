

# Brute force


def helper(index, prev, arr, n):

    if index<0:
        return 0
    dont_take = helper(index-1, prev, arr, n)

    take = 0
    if prev == n:
        take = 1 + helper(index-1, index, arr, n)
    if prev != n and arr[prev] > arr[index]:
        take = 1 + helper(index-1, index, arr, n)
    return max(dont_take, take)

def longestIncreasingSubsequence(arr):
    n = len(arr)

    return helper(n-1, n, arr, n)

print(longestIncreasingSubsequence([10,9,2,5,3,7,101,18]))
