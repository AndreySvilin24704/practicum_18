import time
import functools

def limit_calls(max_calls, period, timeout):
    """
    Limit function execution time and number of calls per period.
    """
    def decorator(func):
        calls = []

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal calls
            now = time.time()
            calls = [t for t in calls if now - t < period]

            if len(calls) >= max_calls:
                raise RuntimeError("Too many calls")

            start = time.time()
            result = func(*args, **kwargs)
            end = time.time()

            if end - start > timeout:
                raise TimeoutError("Execution time exceeded")

            calls.append(now)
            return result
        return wrapper
    return decorator

if __name__ == "__main__":
    @limit_calls(3, 5, 1)
    def test(x):
        time.sleep(x)
        return x

    try:
        print(test(0.5))
        print(test(0.5))
        print(test(0.5))
        print(test(0.5))
    except Exception as e:
        print(type(e).__name__, e)

    try:
        print(test(2))
    except Exception as e:
        print(type(e).__name__, e)
