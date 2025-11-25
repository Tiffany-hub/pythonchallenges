# Write a Python program to check if an integer is the power of another integer.
# Input : 16, 2
# Output : True
def is_power(a, b):
    if a <= 0 or b<= 1:
        return False
    
    while a % b ==0:
        a //=b

    return a == 1

print(is_power(16,2))
