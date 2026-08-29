num = int(input("Enter a 3-digit number: "))

if 100 <= num <= 999:
    rev = 0
    total = 0

    while num > 0:
        digit = num % 10
        rev = rev * 10 + digit
        total = total + digit
        num = num // 10
  
    print("Reverse =", rev)
    print("Sum of digits =", total)
else:
    print("Please enter a valid 3-digit number.")