a = float(input("Enter a number"))
b = float(input("Enter a number"))

print("Choose an option")
print("1. Addition")
print("2.Subtraction(-)")
print("3.Multipication(*)")
print("4.Division(/)")

choice= int(input("Enter a Choice(1/2/3/4):"))

if choice == 1:
    print("Result =", a + b)

elif choice == 2:
    print("Result =", a - b)

elif choice == 3:
    print("Result =", a * b)

elif choice == 4:
    if b != 0:
        print("Result =", a / b)
    else:
        print("Division by zero is not allowed.")

else:
    print("Invalid Choice")