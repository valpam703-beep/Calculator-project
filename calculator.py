print("Simple Calculator")     
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))    
print("choose operation:")
print("1. Addition")
print("2. Subtraction") 
print("3. Multiplication")
print("4. Division")
choice = input("Enter choice (1/2/3/4): ")
if choice == '1':
    result = num1 + num2
    print("Answer: ", result)
elif choice == '2':
    result = num1 - num2
    print("Answer: ", result)
elif choice == '3':
    result = num1 * num2
    print("Answer: ", result)
elif choice == '4':
    result = num1 / num2
    print("Answer: ", result)
else:   
     print("Invalid input")