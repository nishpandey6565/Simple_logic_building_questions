# Merge two sorted lists into one sorted list without using sort() or sorted().

def merge_lists(a, b):
    i = 0
    j = 0
    result = []

    while i < len(a) and j < len(b):

        if a[i] < b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1

    result.extend(a[i:])
    result.extend(b[j:])

    return result


a = [1, 3, 5, 7]
b = [2, 4, 6, 8]

print(merge_lists(a, b))