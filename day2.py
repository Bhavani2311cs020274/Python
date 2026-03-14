#Expresstion Execution

a,b,c=3,4,5
value=a+b*c # * is higher precedence than +
print("where the value is: ",value)

d,e=2,4.6
sum=d+e # if int mutiplyes with flost then the value will be float
print("division: ",d/e) # / operator always results in float
print("sum : ",sum)

# Intiger division

A,B=1.5,3 
C=A//B # int is displayed as float 
print ("intiger division of 1.5 by 3 is : ",C)
print("division of 1.5 by 3 is : ",A/B)

"""in normal division float is displayed but in 
Integrer division (//) it considers float as only int and displayes int as float
example: in normal division 1.5/3 is 0.5 it displays 0.5
        in integer division 1.5//3 is 0.0 becouse it converts float 0.5 to integer 0 and displayes it as float 0.0"""

#integer division is same as floor division
D,E=7,3 #means it will take smaller of equal value of float if 1.3 it takes 1
print("integer division of 7 by 3 is same as floor d: ",D//E)

#Remindeer operator
F,G=7,-3 #reminder will be -ve if denominater is -ve
print("Reminder : ",F%G)

#Input type in python 
#input type is used to take input from users
name=input("Enter your name: ")
age=input("Enter your age: ")
price=float(input("Enter book price:"))
print("Hello , My name is", name, "And my age is", age)
print("Book price is: ",price)

val=(input("Enter a value:"))
print(type(val),val)