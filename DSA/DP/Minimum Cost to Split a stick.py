def helper(n, cuts, i, j):
    if i > j : return 0

    mini = float('inf')

    for k in range(i, j+1):
        ans = cuts[j+1] - cuts[i-1] + helper(n, cuts, i, k-1) + helper(n, cuts, k+1, j)
        mini = min(ans, mini)
    return mini

def minCost(n, cuts):
    
    cuts = [0] + cuts + [n]
    n = len(cuts)
    return helper(n, cuts, 1, n-2)


print(minCost(7, [1,3,4,5]))
