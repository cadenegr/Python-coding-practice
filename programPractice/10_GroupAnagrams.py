def groupAnagrams(strs):
	result_dict = {}

	for word in strs:
		if not word:
			continue
		# sortedKey = sorted(word)
		sortedKey = "".join(sorted(word))
		if sortedKey not in result_dict:
			result_dict[sortedKey] = [word]
		else:
			result_dict[sortedKey].append(word)

			
	return list(result_dict.values())


# ============== TEST CASES ==============

# Test 1: Basic example
result1 = groupAnagrams(["eat", "tea", "ate"])
print(f"Test 1: groupAnagrams(['eat', 'tea', 'ate'])")
print(f"Result: {result1}")
print(f"Expected: groups with 'eat', 'tea', 'ate' together")
print(f"Correct: {len(result1) == 1}\n")

# Test 2: Multiple groups
result2 = groupAnagrams(["eat", "tea", "ate", "bat", "tab", "cat"])
print(f"Test 2: groupAnagrams(['eat', 'tea', 'ate', 'bat', 'tab', 'cat'])")
print(f"Result: {result2}")
print(f"Expected: 3 groups")
print(f"Correct: {len(result2) == 3}\n")

# Test 3: Single words
result3 = groupAnagrams(["a"])
print(f"Test 3: groupAnagrams(['a'])")
print(f"Result: {result3}")
print(f"Expected: [['a']]")
print(f"Correct: {result3 == [['a']]}\n")

# Test 4: No anagrams
result4 = groupAnagrams(["cat", "dog", "bat"])
print(f"Test 4: groupAnagrams(['cat', 'dog', 'bat'])")
print(f"Result: {result4}")
print(f"Expected: 3 separate groups")
print(f"Correct: {len(result4) == 3}\n")

# Test 5: Empty list
result5 = groupAnagrams([])
print(f"Test 5: groupAnagrams([])")
print(f"Result: {result5}")
print(f"Expected: []")
print(f"Correct: {result5 == []}\n")
