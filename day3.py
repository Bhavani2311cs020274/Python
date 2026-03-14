#Condition Statements
name=input("Enter ur Name: ")
age=int(input("enter ur age: "))

if(age<=18):
    print("Not Eligible for voat")
else:
    print("Eligible for voat")

#Exam result

marks=int(input("ENter your marks: "))
if(marks>=90):
    print("Gread A")
elif(marks>=80):
    print("Grade B")
elif(marks>=70):
    print("Grade C")
elif(marks>=60):
    print("Grade D")
else:
    print("Grade F")
    
#Ternary

    
food=(input("food name: "))
eat="YES" if food=="cake" else"NO"
print(eat)