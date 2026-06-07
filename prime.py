n = int(input("Enter a number: "))

flag = True

if n <= 1:
    flag = False
else:
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            flag = False
            break

if flag:
    print("Prime Number")
else:
    print("Not Prime Number")