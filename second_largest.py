numbers = list(map(int, input("Enter numbers: ").split()))

numbers.sort()

print("Second Largest Number =", numbers[-2])