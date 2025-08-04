def calculate():
  """
  Performs basic arithmetic operations based on user input.
  """
  # Get user input for numbers and operator
  num1 = float(input("Enter the first number: "))
  operator = input("Enter an operator (+, -, *, /): ")
  num2 = float(input("Enter the second number: "))

  # Perform calculation based on operator
  if operator == "+":
    result = num1 + num2
  elif operator == "-":
    result = num1 - num2
  elif operator == "*":
    result = num1 * num2
  elif operator == "/":
    if num2 == 0:
      print("Error: Division by zero is not allowed.")
      return
    else:
      result = num1 / num2
  else:
    print("Invalid operator. Please use +, -, *, or /.")
    return

  # Print the result
  print(f"{num1} {operator} {num2} = {result}")

# Keep calculating until user exits
while True:
  calculate()
  choice = input("Do you want to perform another calculation? (y/n): ")
  if choice.lower() != "y":
    break

print("Thank you for using the calculator!")
