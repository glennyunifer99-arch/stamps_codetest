# Create a list of numbers from 1 to 100
numbers = list(range(1, 101))

# Function to check if a number is prime
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Reverse the list
numbers.reverse()

# Process and print based on given rules
output = []
for num in numbers:
    if is_prime(num):
        continue  # Skip prime numbers
    elif num % 15 == 0:
        output.append("FooBar")
    elif num % 3 == 0:
        output.append("Foo")
    elif num % 5 == 0:
        output.append("Bar")
    else:
        output.append(str(num))

# Print all results horizontally
print(" ".join(output))
