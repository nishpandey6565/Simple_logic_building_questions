# Reverse a string without using slicing
# Input: "python"
s = "python"
rev = ""

for char in s:
    rev = char + rev

print(rev)