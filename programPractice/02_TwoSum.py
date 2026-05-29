def twoSum(nums, target):
	# Step 1: Create an empty dictionary to store numbers we've seen
	seen = {}

	# Step 2: Loop through each number and its position
	for i, num in enumerate(nums):
		# Step 3: Calculate what number we need to reach the target
		complement = target - num

		# Step 4: Check if we've already seen the complement
		if complement in seen:
			# Found it! Return both indices
			return [seen[complement], i]
			
		# Step 5: If not found, remember this number for later
		seen[num] = i
	
	# If we get here, no solution exists
	return []


# ============== TEST CASES ==============

# Test 1: Basic example
result1 = twoSum([2, 7, 11, 15], 9)
print(f"Test 1: twoSum([2, 7, 11, 15], 9) = {result1}")
print(f"Expected: [0, 1] | Correct: {result1 == [0, 1]}\n")

# Test 2: Different position
result2 = twoSum([3, 2, 4], 6)
print(f"Test 2: twoSum([3, 2, 4], 6) = {result2}")
print(f"Expected: [1, 2] | Correct: {result2 == [1, 2]}\n")

# Test 3: Same number twice
result3 = twoSum([3, 3], 6)
print(f"Test 3: twoSum([3, 3], 6) = {result3}")
print(f"Expected: [0, 1] | Correct: {result3 == [0, 1]}\n")