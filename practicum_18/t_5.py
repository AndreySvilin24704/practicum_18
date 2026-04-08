from functools import reduce
import math

def product_of_squares(a, b, c):
    """
    Product of perfect squares in [a, b] divisible by c.
    """
    numbers = [x for x in range(a, b + 1) if int(math.sqrt(x))**2 == x and x % c == 0]
    return reduce(lambda x, y: x * y, numbers, 1)

if __name__ == "__main__":
    a, b, c = 1, 100, 4
    print(product_of_squares(a, b, c))
