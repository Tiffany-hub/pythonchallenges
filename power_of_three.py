# Write a Python program to check if a given positive integer is a power of three.
# Input : 9
# Output : True

def is_power_of_three(n):
    if n<= 0:
        return False
    
    while n % 3 == 0:
        n//=3

    return n ==1 

print(is_power_of_three(9))
