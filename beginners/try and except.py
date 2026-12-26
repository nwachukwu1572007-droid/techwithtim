text = input("username: ")

try:
    number = int(text)
    print(number)
except ValueError:
    print("Invalid input. Please enter a valid integer.")