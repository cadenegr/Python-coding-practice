def merge(intervals):
	result = []
	start = 0
	end = 1
	intervals = sorted(intervals, key=lambda x: x[0])
	current_merge = intervals[start]

	for current in intervals:
		if (current_merge[end] >= current[start]):
			current_merge[end] = max(current_merge[end], current[end])
		else:
			result.append(current_merge)
			current_merge = current

	result.append(current_merge)
	return result


# ============== TEST CASES ==============

# Test 1: Basic overlapping
result1 = merge([[1, 3], [2, 6], [8, 10], [15, 18]])
print(f"Test 1: merge([[1,3],[2,6],[8,10],[15,18]]) = {result1}")
print(f"Expected: [[1,6],[8,10],[15,18]] | Correct: {result1 == [[1, 6], [8, 10], [15, 18]]}\n")

# Test 2: All overlapping
result2 = merge([[1, 4], [2, 5], [3, 6]])
print(f"Test 2: merge([[1,4],[2,5],[3,6]]) = {result2}")
print(f"Expected: [[1,6]] | Correct: {result2 == [[1, 6]]}\n")

# Test 3: No overlap
result3 = merge([[1, 2], [3, 4]])
print(f"Test 3: merge([[1,2],[3,4]]) = {result3}")
print(f"Expected: [[1,2],[3,4]] | Correct: {result3 == [[1, 2], [3, 4]]}\n")

# Test 4: Single interval
result4 = merge([[1, 5]])
print(f"Test 4: merge([[1,5]]) = {result4}")
print(f"Expected: [[1,5]] | Correct: {result4 == [[1, 5]]}\n")

# Test 5: Touching intervals (edge case)
result5 = merge([[1, 2], [2, 3]])
print(f"Test 5: merge([[1,2],[2,3]]) = {result5}")
print(f"Expected: [[1,3]] | Correct: {result5 == [[1, 3]]}\n")

# Test 6: Unsorted input
result6 = merge([[4, 5], [1, 3], [2, 4]])
print(f"Test 6: merge([[4,5],[1,3],[2,4]]) = {result6}")
print(f"Expected: [[1,5]] | Correct: {result6 == [[1, 5]]}\n")

# Test 7: Contained interval
result7 = merge([[1, 5], [2, 3]])
print(f"Test 7: merge([[1,5],[2,3]]) = {result7}")
print(f"Expected: [[1,5]] | Correct: {result7 == [[1, 5]]}\n")
