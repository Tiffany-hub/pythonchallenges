# Write a Python program to check if a number is a perfect square.
# Input : 9
# Output : True

import math

def is_perfect_square(n):
    if n < 0:
        return False
    
    root = int(math.sqrt(n))
    return root * root == n

print(is_perfect_square(9))
