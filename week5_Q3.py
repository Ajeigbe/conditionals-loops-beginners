#Grade checker - this pyhton code block checks for the class of grade
score = int(input("Enter score: "))

if 70 <= score <= 100:
    print("A")
elif 60 <= score <= 69:
    print("B")
elif 50 <= score <= 59:
    print("C")
elif 40 <= score <= 49:
    print("D")
elif 0 <= score <= 39:
    print("F")
else:
    print("Invalid score! Please enter a value between 0 and 100.")
