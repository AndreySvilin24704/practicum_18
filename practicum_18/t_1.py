def count_uppercase_substring(s, i, j):
    """Count uppercase letters in s from i to j (1-based)."""
    return len(list(filter(str.isupper, s[i-1:j])))


if __name__ == "__main__":
    s = input()
    i = int(input())
    j = int(input())
    print(count_uppercase_substring(s, i, j))
