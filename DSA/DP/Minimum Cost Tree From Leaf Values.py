

'''
[6,5,3,7,8,9,1]

6,5,3   7,8,9,1

6,5 | 3 | 7,8,9,1
'''
#Brute Force

def max_range(i, j, arr):
    maximum = float('-inf')
    for x in range(i, j+1):
        maximum = max(maximum, arr[x])
    return maximum
    

def helper(l, h, arr):
    if l> h:
        return 0
    if l == h:
        return 0
    if l == h-1:
        return arr[l] * arr[h]
    
    ans = float('inf')
    
    for i in range(l, h):
        max1 = max_range(l, i, arr)
        max2 = max_range(i+1, h, arr) 

        ans = min( ans,  max1 * max2 + helper(l, i, arr) + helper(i+1, h, arr)) 
    
    return  ans

def mctFromLeafValues(arr):
    n = len(arr)
    return helper(0, n-1, arr)


print(mctFromLeafValues([6, 2, 4]))
