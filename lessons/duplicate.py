def duplicate(nums):
    seen = set()
    for num in nums:
        print(num)
        if num in seen:
            return True
        seen.add(num)
    return False
        
print(duplicate([2, 5, 43, 3]))  # Output: False (no duplicates)
print(duplicate([2, 5, 2, 3]))   # Output: True (2 is a duplicate)

