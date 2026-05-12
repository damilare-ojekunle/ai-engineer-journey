def two_sum(nums,target):
    num_dict = {}
    for index , num in enumerate(nums):
        complement = target - num
        if complement in num_dict:
            test = num_dict[complement]
            print("Test",test)
            return[num_dict[complement],index]
        num_dict[num]  = index
    return[]

print(two_sum([2, 9, 11, 15,7], 9))  # Expected Output: [0, 1]
print(two_sum([3, 2, 4], 6))       # Expected Output: [1, 2]
print(two_sum([3, 3], 6))   

