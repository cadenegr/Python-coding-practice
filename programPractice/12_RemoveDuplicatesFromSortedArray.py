def removeDuplicates(nums):
	if not nums:
		return 0

	scan = 0
	for i, num in enumerate(nums):
		if i == 0:
			continue
		if nums[i] == nums[i - 1]:
			continue
		else:
			scan += 1
			nums[scan] = num
	return scan + 1
		



# ============== TEST CASES ==============

# Test 1: Basic duplicates
nums1 = [1, 1, 2]
result1 = removeDuplicates(nums1)
print(f"Test 1: removeDuplicates([1, 1, 2]) = {result1}")
print(f"Array after: {nums1[:result1]}")
print(f"Expected: 2, array [1, 2] | Correct: {result1 == 2 and nums1[:result1] == [1, 2]}\n")

# Test 2: Multiple duplicates
nums2 = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
result2 = removeDuplicates(nums2)
print(f"Test 2: removeDuplicates([0, 0, 1, 1, 1, 2, 2, 3, 3, 4]) = {result2}")
print(f"Array after: {nums2[:result2]}")
print(f"Expected: 5, array [0, 1, 2, 3, 4] | Correct: {result2 == 5 and nums2[:result2] == [0, 1, 2, 3, 4]}\n")

# Test 3: No duplicates
nums3 = [1, 2, 3, 4]
result3 = removeDuplicates(nums3)
print(f"Test 3: removeDuplicates([1, 2, 3, 4]) = {result3}")
print(f"Array after: {nums3[:result3]}")
print(f"Expected: 4 | Correct: {result3 == 4}\n")

# Test 4: Single element
nums4 = [1]
result4 = removeDuplicates(nums4)
print(f"Test 4: removeDuplicates([1]) = {result4}")
print(f"Expected: 1 | Correct: {result4 == 1}\n")

# Test 5: All same
nums5 = [1, 1, 1, 1, 1]
result5 = removeDuplicates(nums5)
print(f"Test 5: removeDuplicates([1, 1, 1, 1, 1]) = {result5}")
print(f"Array after: {nums5[:result5]}")
print(f"Expected: 1, array [1] | Correct: {result5 == 1 and nums5[:result5] == [1]}\n")
