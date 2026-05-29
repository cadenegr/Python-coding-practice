def validAnagram(s, t):
	if sorted(s) == sorted(t):
		return True
	return False


def	validAnagramSecond(s, t):
	if len(s) != len(t):
		return False
	char_count = {}

	for char in s:
		if char in char_count:
			char_count[char] += 1
		else:
			char_count[char] = 1
	for char in t:
		if char not in char_count:
			return False
		char_count[char] -= 1
		if char_count[char] < 0:
			return False
	return True


	
# Simple cases
result1 = validAnagram("listen", "silent")
print(f"Test 1: validAnagram('listen', 'silent') = {result1}")
print(f"Expected: True | Correct: {result1 == True}\n")

result1 = validAnagramSecond("listen", "silent")
print(f"Test 1: validAnagramSecond('listen', 'silent') = {result1}")
print(f"Expected: True | Correct: {result1 == True}\n")

result2 = validAnagram("hello", "world")
print(f"Test 2: validAnagram('hello', 'world') = {result2}")
print(f"Expected: False | Correct: {result2 == True}\n")

result2 = validAnagramSecond("hello", "world")
print(f"Test 2: validAnagramSecond('hello', 'world') = {result2}")
print(f"Expected: False | Correct: {result2 == True}\n")

result3 = validAnagram("a", "a")
print(f"Test 3: validAnagram('a', 'a') = {result3}")
print(f"Expected: True | Correct: {result3 == False}\n")

result3 = validAnagramSecond("a", "a")
print(f"Test 3: validAnagramSecond('a', 'a') = {result3}")
print(f"Expected: True | Correct: {result3 == False}\n")
# Medium cases
result4 = validAnagram("ab", "a")
print(f"Test 4: validAnagram('ab', 'a') = {result4}")
print(f"Expected: False | Correct: {result4 == False}\n")

result4 = validAnagramSecond("ab", "a")
print(f"Test 4: validAnagramSecond('ab', 'a') = {result4}")
print(f"Expected: False | Correct: {result4 == False}\n")

# result5 = validAnagram("")
# print(f"Test 5: validAnagram('') = {result5}")
# print(f"Expected: True | Correct: {result5 == True}\n")

# result6 = validAnagram("((()))")
# print(f"Test 6: validAnagram('((()))') = {result6}")
# print(f"Expected: True | Correct: {result6 == True}\n")

# result7 = validAnagram("(]({[]})")
# print(f"Test 7: validAnagram('(]({[]}))') = {result7}")
# print(f"Expected: False | Correct: {result7 == False}\n")