# Write a Python program to find the starting number, under ten thousand will create the longest chain.
# From Wikipedia - The Collatz conjecture is a conjecture in mathematics that concerns a sequence defined as follows: start with any positive integer n. Then each term is obtained from the previous term as follows: if the previous term is even, the next term is one half the previous term. If the previous term is odd, the next term is 3 times the previous term plus 1. The conjecture is that no matter what value of n, the sequence will always reach 1.

def collatz_length(n):
    count = 1
    while n !=1:
        if n % 2==0:
            n = n // 2
        else:
            n = 3 * n +1
        count += 1
    return count

longest_start = 1
longest_chain = 1

for i in range (1 , 10000):
    current_length = collatz_length(i)
    if current_length > longest_chain:
        longest_chain = current_length
        longesr_start = i

print("starting number:" , longest_start)
print("longest chain length:", longest_chain)   