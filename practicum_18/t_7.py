import json

def to_json(func):
    """
    Decorator that converts the return value of a function to JSON.
    """
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return json.dumps(result)
    return wrapper

if __name__ == "__main__":
    @to_json
    def get_dict():
        return {"name": "Alice", "age": 30}

    @to_json
    def get_list(n):
        return list(range(n))

    @to_json
    def get_nested():
        return {"users": [{"name": "Bob"}, {"name": "Carol"}], "count": 2}

    print(get_dict())
    print(get_list(5))
    print(get_nested())
