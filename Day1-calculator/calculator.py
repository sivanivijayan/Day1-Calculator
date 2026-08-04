num1=float(input("Enter the first number:"))
num2=float(input("Enter the second number:"))
addition=num1 + num2
subtraction=num1 - num2
multiplication=num1 * num2
print("____Results____")
print(f"Addition: {addition}")
print(f"Subtraction: {subtraction}")
print(f"Multiplication: {multiplication}")

if num2 !=0:
    print(f"Division: {num1/num2}")
    print(f"Floor Division: {num1//num2}")
    print(f"Modulus: {num1 % num2}")
else:
    print("Division: Cannot be divided by 0")
    print("Floor Division: Cannot be divided by 0")
    print("Modulus: Cannot be divided by 0")
print(f"Exponentiation: {num1 ** num2}")