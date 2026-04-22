def is_prime(n):
    # Numbers less than 2 are not prime
    if n < 2:
        return False
    # Check divisibility from 2 up to √n
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

num = int(input("Enter a number: "))
print(is_prime(num))