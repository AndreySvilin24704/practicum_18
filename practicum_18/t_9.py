import json

def to_format(fmt=None):
    """
    Decorate function to return data in JSON, XML or YAML format.
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            data = func(*args, **kwargs)

            if fmt is None or fmt == "json":
                return json.dumps(data)

            if fmt == "xml":
                def to_xml(d, root="root"):
                    if isinstance(d, dict):
                        return f"<{root}>" + "".join(to_xml(v, k) for k, v in d.items()) + f"</{root}>"
                    if isinstance(d, list):
                        return "".join(to_xml(v, root) for v in d)
                    return f"<{root}>{d}</{root}>"
                return to_xml(data)

            if fmt == "yaml":
                def to_yaml(d, indent=0):
                    space = "  " * indent
                    if isinstance(d, dict):
                        return "\n".join(f"{space}{k}:\n{to_yaml(v, indent+1)}" for k, v in d.items())
                    if isinstance(d, list):
                        return "\n".join(f"{space}- {to_yaml(v, indent+1).lstrip()}" for v in d)
                    return f"{space}{d}"
                return to_yaml(data)

            return data
        return wrapper
    return decorator

if __name__ == "__main__":
    @to_format()
    def get_data():
        return {"name": "Alice", "age": 25}

    @to_format("xml")
    def get_user():
        return {"user": {"name": "Bob", "id": 1}}

    @to_format("yaml")
    def get_list():
        return {"items": [1, 2, 3]}

    print(get_data())
    print(get_user())
    print(get_list())
