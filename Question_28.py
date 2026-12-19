# Move all zeros to the end
numbers = [0, 1, 0, 3, 12]

result = []

for num in numbers:
    if num != 0:
        result.append(num)

zeros = numbers.count(0)

result.extend([0] * zeros)

print(result)