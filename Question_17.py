# Question: Given an unsorted array of integers, find the length of the longest consective sequence.

nums=[100,4,200,1,3,2]

num_set =set(nums)

longest=0

for num in num_set:
    if num - 1 not in num_set:
        current = num
        count = 1

        while current + 1 in num_set:
            current += 1
            count += 1

        longest = max(longest, count)
print(longest)