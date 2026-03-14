# conversion

"""conversion type changes the data type to another data type automativcally
for example : int to float """

a=5
b=2.5
print(a+b)  #=>5.0+2.5=7.5 (int is converted to float)

#type casting

"""type casting only works when the data of present variable can be fitted into the new variable
for example string "hello" cannot be converted to int or float"""

c="10" #string and float cannot be added directly
d=5
e=float(c) #string to float or int conversion
print(e+d)

#practice

A=int(input("Enter a number:"))
B=(int(input("Enter another number:")))

print("sum of A and B is: ",A+B)

#area of square

square=float(input("Enter side of square: ")) 
print("Area of square is: ",square**2)#area of square = side*side

#average of two numbers

C=float(input("Enter a value:"))
D=float(input("Enter another value:"))

print("avarage of C and D is: ",(C+D)/2)

#print true if num1 is greater than or equal to num2

num1=int(input ("Enter first integer: "))
num2=int(input("enter secound integer: "))
print("num1 is grater then or equal to num2: ", num1>=num2)