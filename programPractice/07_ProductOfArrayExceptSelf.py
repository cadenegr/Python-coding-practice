def	prodArr(nums):
	output = [1] * len(nums)
	left_product = 1
	right_product = 1

	for i in range(len(nums)):
		output[i] *= left_product
		left_product *= nums[i]

	for i in reversed(range(len(nums))):
		output[i] *= right_product
		right_product *= nums[i]
	
	return output


# ============== TEST CASES ==============

# Test 1: Basic example
result1 = prodArr([1, 2, 3, 4])
print(f"Test 1: prodArr([1, 2, 3, 4]) = {result1}")
print(f"Expected: [24, 12, 8, 6] | Correct: {result1 == [24, 12, 8, 6]}\n")

# Test 2: With zero
result2 = prodArr([-1, 1, 0, -3, 3])
print(f"Test 2: prodArr([-1, 1, 0, -3, 3]) = {result2}")
print(f"Expected: [0, 0, 9, 0, 0] | Correct: {result2 == [0, 0, 9, 0, 0]}\n")

# Test 3: Two elements
result3 = prodArr([2, 3])
print(f"Test 3: prodArr([2, 3]) = {result3}")
print(f"Expected: [3, 2] | Correct: {result3 == [3, 2]}\n")

# Test 4: With negatives
result4 = prodArr([2, -3, 4])
print(f"Test 4: prodArr([2, -3, 4]) = {result4}")
print(f"Expected: [-12, 8, -6] | Correct: {result4 == [-12, 8, -6]}\n")
	