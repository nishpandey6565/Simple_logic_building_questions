#Rotate an array to the right by K positions.

nums=[1,2,3,4,5,6,7,8]

k=3

k= k% len(nums)

rotated = nums[-k:] + nums[:-k]

print(rotated)