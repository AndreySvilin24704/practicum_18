import json

def sort_by_number_desc(json_input):
    """
    Sort list of [string, number] by number in descending order.
    """
    data = json.loads(json_input)
    data.sort(key=lambda x: x[1], reverse=True)
    return data

if __name__ == "__main__":
    json_input = '[["apple", 5], ["banana", 2], ["cherry", 7]]'
    print(sort_by_number_desc(json_input))
