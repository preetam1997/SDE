'''
Input: arr[] = [2, 1, 3, 4]
Output: 20

'''
#Brute Force

def helper(arr, i, j):
    if i == j:
        return 0
    mini = float('inf')
    for k in range(i, j): # take till j-1 as split can happen between 2 elements
        ans = arr[i-1] * arr[k] * arr[j] + helper(arr, i, k) + helper(arr, k+1, j)
        mini = min(mini, ans)
    return mini

def mcm (arr):
    n = len(arr)
    return helper(arr, 1, n-1)

print(mcm([2, 1, 3, 4]))
