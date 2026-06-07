n = int(input("Enter N: "))

numbers = list(map(int, input("Enter N-1 numbers: ").split()))

expected_sum = n * (n + 1) // 2
actual_sum = sum(numbers)

missing = expected_sum - actual_sum

print("Missing Number =", missing)