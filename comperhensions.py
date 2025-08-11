# 1. Perfect squares (1 to 100)
perfect_squares = [x for x in range(1, 101) if int(x**0.5)**2 == x]
print("Perfect Squares:", perfect_squares)

# Neon numbers (square sum of digits == number)
neon_numbers = [x for x in range(1, 101) if sum(int(d)**2 for d in str(x**2)) == x]
print("Neon Numbers:", neon_numbers)

# Sunny numbers (n+1 is perfect square)
sunny_numbers = [x for x in range(1, 101) if int((x+1)**0.5)**2 == x+1]
print("Sunny Numbers:", sunny_numbers)

# 2. Reverse strings in a list
words = ["python", "hello", "world"]
reversed_words = [word[::-1] for word in words]
print("Reversed Words:", reversed_words)
