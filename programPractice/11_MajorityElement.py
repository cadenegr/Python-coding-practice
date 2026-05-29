def majorityElement(nums):
	count_dict = {}
	for num in nums:
		if num in count_dict:
			count_dict[num] += 1
		else:
			count_dict[num] = 1
		max_count = max(count_dict.values())
		if max_count > len(nums) // 2:
			return num



# ============== TEST CASES ==============

# Test 1: Clear majority
result1 = majorityElement([3, 2, 3])
print(f"Test 1: majorityElement([3, 2, 3]) = {result1}")
print(f"Expected: 3 | Correct: {result1 == 3}\n")

# Test 2: Majority at start
result2 = majorityElement([2, 2, 1, 1, 1, 2, 2])
print(f"Test 2: majorityElement([2, 2, 1, 1, 1, 2, 2]) = {result2}")
print(f"Expected: 2 | Correct: {result2 == 2}\n")

# Test 3: Single element
result3 = majorityElement([1])
print(f"Test 3: majorityElement([1]) = {result3}")
print(f"Expected: 1 | Correct: {result3 == 1}\n")

# Test 4: Exactly half
result4 = majorityElement([1, 1, 2, 2, 2])
print(f"Test 4: majorityElement([1, 1, 2, 2, 2]) = {result4}")
print(f"Expected: 2 | Correct: {result4 == 2}\n")

# Test 5: Negative numbers
result5 = majorityElement([-1, -1, -1, 2, 2])
print(f"Test 5: majorityElement([-1, -1, -1, 2, 2]) = {result5}")
print(f"Expected: -1 | Correct: {result5 == -1}\n")

# Test 6: Large array
result6 = majorityElement([1]*501 + [2]*499)
print(f"Test 6: majorityElement([1]*501 + [2]*499) = {result6}")
print(f"Expected: 1 | Correct: {result6 == 1}\n")
