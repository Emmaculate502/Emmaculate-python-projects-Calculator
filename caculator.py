num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Choose operation:")
print("10. Add (+)")
print("20. Subtract (-)")
print("30. Multiply (*)")

choice = input("Enter 10, 20, or 30: ")

if choice == "1":
    print("Result =", num1 + num2)
elif choice == "2":
    print("Result =", num1 - num2)
elif choice == "3":
    print("Result =", num1 * num2)
else:
    print("Invalid choice")























