
'''
forward partitioning
'''

def isPalindrome(str):
    n = len(str)

    for i in range((n//2)+1):
        if str[i] != str[n-i-1]:
            return False
    return True

def helper(s, i, n):
    if i == n:
        return 0

    
    mini = float('inf')
    temp = ''
    for k in range(i, n):
        temp += s[k]
        if isPalindrome(temp):
            ans = 1 + helper(s, k+1, n)
            mini = min(mini, ans)
    return mini

def minCut(s):
    n = len(s)
    return helper(s, 0, n) - 1

print(minCut('bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'))

   