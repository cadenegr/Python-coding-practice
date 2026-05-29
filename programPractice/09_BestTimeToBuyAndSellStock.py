def maxProfit(prices):
	max_profit = 0
	min_price = prices[0]
	profit = 0
	for price in prices:
		profit = price - min_price

		max_profit = max(max_profit, profit)

		min_price = min(min_price, price)
	return max_profit



# ============== TEST CASES ==============

# Test 1: Basic profit
result1 = maxProfit([7, 1, 5, 3, 6, 4])
print(f"Test 1: maxProfit([7, 1, 5, 3, 6, 4]) = {result1}")
print(f"Expected: 5 (buy at 1, sell at 6) | Correct: {result1 == 5}\n")

# Test 2: No profit (decreasing)
result2 = maxProfit([7, 6, 4, 3, 1])
print(f"Test 2: maxProfit([7, 6, 4, 3, 1]) = {result2}")
print(f"Expected: 0 | Correct: {result2 == 0}\n")

# Test 3: Single transaction
result3 = maxProfit([2, 4, 1])
print(f"Test 3: maxProfit([2, 4, 1]) = {result3}")
print(f"Expected: 2 (buy at 2, sell at 4) | Correct: {result3 == 2}\n")

# Test 4: Buy at start, sell at end
result4 = maxProfit([1, 2, 3, 4, 5])
print(f"Test 4: maxProfit([1, 2, 3, 4, 5]) = {result4}")
print(f"Expected: 4 (buy at 1, sell at 5) | Correct: {result4 == 4}\n")

# Test 5: Two elements
result5 = maxProfit([3, 2])
print(f"Test 5: maxProfit([3, 2]) = {result5}")
print(f"Expected: 0 | Correct: {result5 == 0}\n")

# Test 6: Two elements profitable
result6 = maxProfit([2, 7])
print(f"Test 6: maxProfit([2, 7]) = {result6}")
print(f"Expected: 5 | Correct: {result6 == 5}\n")

# Test 7: Multiple peaks
result7 = maxProfit([3, 2, 6, 5, 0, 3])
print(f"Test 7: maxProfit([3, 2, 6, 5, 0, 3]) = {result7}")
print(f"Expected: 4 (buy at 2, sell at 6) | Correct: {result7 == 4}\n")
