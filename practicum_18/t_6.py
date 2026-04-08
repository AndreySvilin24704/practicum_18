def print_result(func):
    """
    Decorator that prints the result of a function with one argument.
    """
    def wrapper(arg):
        result = func(arg)
        print(result)
        return result
    return wrapper

if __name__ == "__main__":
    @print_result
    def square(x):
        return x * x

    square(5)
