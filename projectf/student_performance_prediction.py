print("Student Performance Prediction")

name = input("Enter student name: ")
marks = float(input("Enter student marks: "))

if marks >= 50:
    print(name, "has passed.")
else:
    print(name, "has not passed.")