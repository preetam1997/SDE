

'''
Input: text1 = "abcde", text2 = "acedef" 
Output: 3  
Explanation: The longest common subsequence is "ace" and its length is 3.

'''
# Brute Force
def helper(i, j, text1, text2):
    
    if i<0 or j<0:
        return 0

    if text1[i] == text2[j]:
        ans =  1 + helper(i-1, j-1, text1, text2)
    else:
        option1 = helper(i-1, j, text1, text2)
        option2 = helper(i, j-1, text1, text2)
        ans = max(option1, option2)
    
    return ans

def longestCommonSubsequence(text1, text2):

    n1 = len(text1)
    n2 = len(text2)
    return helper(n1-1, n2-1, text1, text2)

print(longestCommonSubsequence("abcde", "aceswdf"))