def containsDuplicate(nums):
	# Step 1: Create an empty set to store numbers we've seen
	seen = set()
	
	# Step 2: Loop through each number
	for num in nums:
		# Step 3: Check if we've already seen this number
		if num in seen:
			return True  # Found duplicate!
		
		# Step 4: If not seen before, add it to the set
		seen.add(num)
	
	# If we get here, no duplicates
	return False


# ============== TEST CASES ==============

result1 = containsDuplicate([1, 2, 3, 1])
print(f"Test 1: containsDuplicate([1, 2, 3, 1]) = {result1}")
print(f"Expected: True | Correct: {result1 == True}\n")

result2 = containsDuplicate([1, 2, 3, 4])
print(f"Test 2: containsDuplicate([1, 2, 3, 4]) = {result2}")
print(f"Expected: False | Correct: {result2 == False}\n")

result3 = containsDuplicate([99, 99])
print(f"Test 3: containsDuplicate([99, 99]) = {result3}")
print(f"Expected: True | Correct: {result3 == True}\n")