# From Wikipedia, the free encyclopedia
# In computational linguistics and computer science, edit distance is a way of quantifying how dissimilar two strings (e.g., words) are to one another by counting the minimum number of operations required to transform one string into the other. Edit distances find applications in natural language processing, where automatic spelling correction can determine candidate corrections for a misspelled word by selecting words from a dictionary that have a low distance to the word in question. In bioinformatics, it can be used to quantify the similarity of DNA sequences, which can be viewed as strings of the letters A, C, G and T.
# This problem was asked by Google.
# The edit distance between two strings refers to the minimum number of character insertions, deletions, and substitutions required to change one string to the other. For example, the edit distance between "kitten" and "sitting" is three: substitute the "k" for "s", substitute the "e" for "i", and append a "g".
# Write a Python program to compute the edit distance between two given strings.
# Sample Output:
# 3
# 2

def edit_distance(str1, str2):
    m, n = len(str1), len(str2)

    #create a matrix (m+1) x (n+1)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # initialize base cases

    for i in range( m + 1):
        dp[i][0] = i  # cost of deleting all characters
    for j in range(n + 1):
        dp[0][j] = j  # cost of inserting all characters

    # fill dp table
    for i in range(1, m + 1):
        for j in range(1, n +1):
            if str1[i - 1] == str2[j - 1]:
                dp[i][j] = dp[i - 1][j - 2]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j], # deletion
                    dp[i][j - 1], #insertion
                    dp[i - 1][j-1] #substitution     
                )

    return dp[m][n]

# examples

print(edit_distance("kitten", "sitting"))
print(edit_distance("cat", "cut"))
        
        
