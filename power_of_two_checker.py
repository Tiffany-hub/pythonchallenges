# Write a Python program to check if a given positive integer is a power of two.
# Input : 4
# Output : True


def is_power_of_two_bitwise(n):
    if n<= 0:
        return False
    return (n & (n -1)) == 0


def is_power_of_two_loop(n):
    if n<= 0:
        return  False
    while n % 2 ==0:
        n //=2
    return n ==1


print (is_power_of_two_bitwise(4))
print (is_power_of_two_loop(4))

