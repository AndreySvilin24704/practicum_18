def count_numbers(a, b, c, d):
    """
    Count numbers in [a, b] not divisible by c and ending with d.
    """
    return sum(map(lambda x: 1 if x % c != 0 and x % 10 == d else 0, range(a, b + 1)))

if __name__ == "__main__":
    a, b, c, d = 10, 50, 3, 7
    result = count_numbers(a, b, c, d)
    print(f"Count of numbers in [{a}, {b}] not divisible by {c} and ending with {d}: {result}")
