# Write a Python program to flatten a nested list.

def flatten_list(nested):
    result = []

    for item in nested:

        if isinstance(item, list):
            result.extend(flatten_list(item))

        else:
            result.append(item)

    return result


nested = [1, [2, 3], [4, [5, 6]], 7]

print(flatten_list(nested))