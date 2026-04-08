import functools
import datetime

def log_exceptions(log_file):
    """
    Decorator that logs exceptions to a specified log file with date, time, and exception type.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                with open(log_file, "a") as f:
                    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    f.write(f"{now} - {type(e).__name__}: {e}\n")
                raise
        return wrapper
    return decorator

if __name__ == "__main__":
    @log_exceptions("error_log.txt")
    def divide(a, b):
        return a / b

    try:
        divide(10, 0)
    except ZeroDivisionError:
        pass

    try:
        divide("10", 2)
    except TypeError:
        pass
