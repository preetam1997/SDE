
'''
Same as LC 120 Triangle

[
    [2],
    [3,4],
    [6,5,7],
    [4,1,8,3]
]

'''

# Brute Force:

def helper(i, j, triangle, n):
    if i == n-1:
        return triangle[i][j]

    down = triangle[i][j] + helper(i+1, j, triangle, n)
    diagonal = triangle[i][j] + helper(i+1, j+1, triangle, n)
    return min(down, diagonal)

def solve(triangle):
    n = len(triangle)
    return helper(0, 0, triangle, n)

val = solve(

[
    [2],
    [3,4],
    [6,5,7],
    [4,1,8,3]
]


)

print(val)
    