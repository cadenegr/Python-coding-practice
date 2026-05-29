def firstUniqueChar(s):
	char_count = {}

	for char in s:
		if char in char_count:
			char_count[char] += 1
		else:
			char_count[char] = 1
	for i, char in enumerate(s):
		# print(char)
		# print(char_count)
		if char in char_count:
			if char_count[char] == 1:
				return i
	return -1

res1 = firstUniqueChar("Carlos")
print(f"Test 'Carlos', Output must be 0, Output: {res1}")

res2 = firstUniqueChar("mmiinnaatoo")
print(f"Test 'mmiinnaatoo', Output must be 2, Output: {res2}")

res3 = firstUniqueChar("aabbc")
print(f"Test 'aabbc', Output must be -1, Output: {res3}")

res4 = firstUniqueChar("aaaal")
print(f"Test 'aaaal', Output must be 0, Output: {res4}")