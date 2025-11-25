# Write a Python program to check if a given positive integer is a power of four.
# Input : 4
# Output : True

def is_power_of_four(n):
    if n<= 0:
        return False
    
    while n % 4 == 0:
        n//=4

    return n ==1
print(is_power_of_four(4))