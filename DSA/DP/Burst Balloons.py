
'''
Example 1:

Input: nums = [3,1,5,8]
Output: 167
Explanation:
nums = [3,1,5,8] --> [3,5,8] --> [3,8] --> [8] --> []
coins =  3*1*5    +   3*5*8   +  1*3*8  + 1*8*1 = 167

'''
# Brute Force
def helper(nums, i, j):
    if i > j :
        return 0
    
    maxi = float('-inf')

    for k in range(i, j+1):
        ans = nums[i-1] * nums[k] * nums[j+1] + helper(nums, i, k-1) + helper(nums, k+1, j)
        maxi = max(maxi, ans)
    return maxi

# memoization
def helper(nums, i, j):
    if i > j :
        return 0
    
    maxi = float('-inf')

    for k in range(i, j+1):
        ans = nums[i-1] * nums[k] * nums[j+1] + helper(nums, i, k-1) + helper(nums, k+1, j)
        maxi = max(maxi, ans)
    return maxi


def maxCoins(nums):
    
    nums = [1] + nums + [1]    
    n = len(nums)
    print(nums)
    return helper(nums, 1, n-2)

print(maxCoins([3,1,5,8]))