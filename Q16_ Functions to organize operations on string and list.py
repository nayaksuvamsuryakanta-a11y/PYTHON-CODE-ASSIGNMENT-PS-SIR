# Q16: Functions to organize operations
def string_ops(s):
    return f"Length: {len(s)}, Reversed: {s[::-1]}, Uppercase: {s.upper()}"

def list_ops(lst):
    return f"Sum: {sum(lst)}, Max: {max(lst)}, Sorted: {sorted(lst)}"

# Example usage
s = "function"
lst = [5, 2, 8, 1]
print(string_ops(s))
print(list_ops(lst))