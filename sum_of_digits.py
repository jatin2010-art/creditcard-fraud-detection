def sum_of_digits(n):
    n = abs(n)  # Ensure the number is positive
    total = 0
    while n > 0:
        total += n % 10  # Add the last digit
        n //= 10         # Remove the last digit
    return total
