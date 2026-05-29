def	slidingWindow(s):
	left = 0
	char_map = {}
	max_length = 0

	for right, char in enumerate(s):
		if char in char_map:
			left = max(left, char_map[char] + 1)

		char_map[char] = right
		current_length = right - left + 1
		max_length = max(current_length, max_length)
	return max_length

res1 = slidingWindow("abcabcbb")
print(f"Test 'abcabcbb', Output must be 3, Output: {res1}")

res2 = slidingWindow("bbbbb")
print(f"Test 'bbbbb', Output must be 1, Output: {res2}")

res3 = slidingWindow("pwwkew")
print(f"Test 'pwwkew', Output must be 3, Output: {res3}")
