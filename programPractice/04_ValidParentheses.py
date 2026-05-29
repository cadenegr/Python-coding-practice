def isValid(s):
    # Step 1: Create an empty stack
    stack = []
    
    # Step 2: Create a mapping of closing brackets to opening brackets
    pairs = {
        ")": "(",
        "]": "[",
        "}": "{"
    }
    
    # Step 3: Loop through each character in the string
    for char in s:
        # Step 4: If it's a closing bracket
        if char in pairs:
            # Check if stack is empty OR top of stack doesn't match
            if not stack or stack[-1] != pairs[char]:
                return False
            
            # If it matches, remove the opening bracket from stack
            stack.pop()
        
        # Step 5: If it's an opening bracket, add to stack
        else:
            stack.append(char)
    
    # Step 6: At the end, stack should be empty
    # (all opening brackets should have been matched)
    return len(stack) == 0


# ============== TEST CASES ==============

# Simple cases
result1 = isValid("()")
print(f"Test 1: isValid('()') = {result1}")
print(f"Expected: True | Correct: {result1 == True}\n")

result2 = isValid("([{}])")
print(f"Test 2: isValid('(['{''}'])') = {result2}")
print(f"Expected: True | Correct: {result2 == True}\n")

result3 = isValid("([)]")
print(f"Test 3: isValid('([)]') = {result3}")
print(f"Expected: False | Correct: {result3 == False}\n")

# Medium cases
result4 = isValid("(")
print(f"Test 4: isValid('(') = {result4}")
print(f"Expected: False | Correct: {result4 == False}\n")

result5 = isValid("")
print(f"Test 5: isValid('') = {result5}")
print(f"Expected: True | Correct: {result5 == True}\n")

result6 = isValid("((()))")
print(f"Test 6: isValid('((()))') = {result6}")
print(f"Expected: True | Correct: {result6 == True}\n")

result7 = isValid("(]({[]})")
print(f"Test 7: isValid('(]({[]}))') = {result7}")
print(f"Expected: False | Correct: {result7 == False}\n")