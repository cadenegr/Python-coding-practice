def threeSum(nums):
    result = []
    nums = sorted(nums)

    for i, num in enumerate(nums):
        if num > 0:
            break
        
        # Skip duplicate num
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        left = i + 1
        right = len(nums) - 1
        while left < right:
            sum = num + nums[left] + nums[right]
            if sum == 0:
                result.append([num, nums[left], nums[right]])  # ← Create list with 3 elements
                
                # Skip duplicates on left
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                # Skip duplicates on right
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                
                left += 1
                right -= 1
            elif sum < 0:
                left += 1
            else:
                right -= 1
    return result
		


# ============== TEST CASES ==============

# Test 1: Basic triplets
result1 = threeSum([-1, 0, 1, 2, -1, -4])
print(f"Test 1: threeSum([-1, 0, 1, 2, -1, -4])")
print(f"Result: {result1}")
print(f"Expected: [[-1, -1, 2], [-1, 0, 1]] | Correct: {sorted(result1) == sorted([[-1, -1, 2], [-1, 0, 1]])}\n")

# Test 2: No triplets
result2 = threeSum([0, 1, 1])
print(f"Test 2: threeSum([0, 1, 1])")
print(f"Result: {result2}")
print(f"Expected: [] | Correct: {result2 == []}\n")

# Test 3: All zeros
result3 = threeSum([0, 0, 0, 0])
print(f"Test 3: threeSum([0, 0, 0, 0])")
print(f"Result: {result3}")
print(f"Expected: [[0, 0, 0]] | Correct: {result3 == [[0, 0, 0]]}\n")

# Test 4: With duplicates
result4 = threeSum([-2, 0, 1, 1, 2])
print(f"Test 4: threeSum([-2, 0, 1, 1, 2])")
print(f"Result: {result4}")
print(f"Expected: [[-2, 0, 2], [-2, 1, 1]] | Correct: {sorted(result4) == sorted([[-2, 0, 2], [-2, 1, 1]])}\n")

# Test 5: Negative numbers
result5 = threeSum([-4, -2, -2, -2, 0, 1, 2, 2, 2, 3, 3, 4, 4, 6, 6])
print(f"Test 5: threeSum([-4, -2, -2, -2, 0, 1, 2, 2, 2, 3, 3, 4, 4, 6, 6])")
print(f"Result count: {len(result5)}")
print(f"No duplicates: {len(result5) == len(set(map(tuple, result5)))}\n")

# Test 6: Empty/small arrays
result6 = threeSum([0, 0])
print(f"Test 6: threeSum([0, 0])")
print(f"Result: {result6}")
print(f"Expected: [] | Correct: {result6 == []}\n")
