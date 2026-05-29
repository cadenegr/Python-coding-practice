def isPalindrome(s):
	left = 0
	right = len(s) - 1
	while left < right:
		if not s[left].isalnum():
			left += 1
			continue
		if not s[right].isalnum():
			right -= 1
			continue
		if s[left].lower() == s[right].lower():
			left += 1
			right -= 1
		else:
			return False
	return True


# ============== TEST CASES ==============

# Test 1: Classic palindrome with spaces and punctuation
result1 = isPalindrome("A man, a plan, a canal: Panama")
print(f"Test 1: isPalindrome('A man, a plan, a canal: Panama') = {result1}")
print(f"Expected: True | Correct: {result1 == True}\n")

# Test 2: Not a palindrome
result2 = isPalindrome("race a car")
print(f"Test 2: isPalindrome('race a car') = {result2}")
print(f"Expected: False | Correct: {result2 == False}\n")

# Test 3: Empty string (edge case)
result3 = isPalindrome(" ")
print(f"Test 3: isPalindrome(' ') = {result3}")
print(f"Expected: True | Correct: {result3 == True}\n")

# Test 4: Single character
result4 = isPalindrome("a")
print(f"Test 4: isPalindrome('a') = {result4}")
print(f"Expected: True | Correct: {result4 == True}\n")

# Test 5: With numbers
result5 = isPalindrome("0P")
print(f"Test 5: isPalindrome('0P') = {result5}")
print(f"Expected: False | Correct: {result5 == False}\n")

# Test 6: Only numbers
result6 = isPalindrome("12321")
print(f"Test 6: isPalindrome('12321') = {result6}")
print(f"Expected: True | Correct: {result6 == True}\n")
