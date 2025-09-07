user_number = int(input("Enter number: "))

try:
  if user_number % 2 == 0:
    print("Number is even")
  else:
    print("Number is odd")
except ValueError:
  print("Invalid input")

