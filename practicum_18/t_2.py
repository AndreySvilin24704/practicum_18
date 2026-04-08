def sum_multiples(a, b, c, d):
    """Return sum of numbers in [a, b] divisible by c and d."""
    return sum(filter(lambda x: x % c == 0 and x % d == 0, range(a, b + 1)))


if __name__ == "__main__":
    a = int(input())
    b = int(input())
    c = int(input())
    d = int(input())
    print(sum_multiples(a, b, c, d))
