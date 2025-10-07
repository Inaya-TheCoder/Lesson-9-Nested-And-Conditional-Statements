atten = int(input("Enter the Attendance of the Student:"))
medical = input("Do You Have Medical Issue?:")
if (medical=="yes"):
    print("You Can Take The Exam")
else:
    if (atten>=75):
        print("You can Take The Exam")
    else:
        print("You Cannot Take The Exam")