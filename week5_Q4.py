#Password prompt - this code block asks the user to input a password
correct_password = "python123"
password = input("Enter password: ")

while password != correct_password:
    print("Wrong password, try again.")
    password = input("Enter password: ")

print("Password accepted!")
