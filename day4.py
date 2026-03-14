"""Python Operator Precedence
operational precedence from highest to lowest:
relational and comparison (==, !=, >, <, >=, <=)
assignment(=,+=, -=, *=, /=, %=, //=, **=)
arithmetic (+, -, *, /, %, //, **)
logical (not and or)
bitwise (&, |, ^, ~, <<, >>)
membership (in ,not in)
identity (is , isnot)"""

#Arthametic operators

a,b=10,3
print("a + b =",a + b) #Addition
print("a-b=",a-b)   #Subtraction
print("a*b=",a*b)
print("a/b=",a/b) #division
print("a**b=",a**b) #exponent
print("a//b=",a//b) #modulus

#Relational operaters

x,y=10,20

print("x==y:",x==y)
print("x!=y:",x!=y)
print("x>=y:",x>=y)
print("x<=y:",x<=y)
print("x<y:",x<y)
print("x>y:",x>y)

#assignment operators

num=5 #(= assignment operator)
num += 10 #num=num+10 -> 5+10=15
"""num-=5
num*=5
num/=5
num%=5"""
print("num:",num)

#logical operators
#logical operators work on boolean values (True and False)

"""not=(True gives False and false gives True)
and=(if both are True gives True if anyone is False gives False) this and that
or=(if anyone is True gives True if all are False gives False)"""

val1=True
val2=False
print("Or operator:",val1 or val2)
print("and Operatore:",a>b and val1)
print("not operater val1:",not val1)
print("not operater val2:",not val2)
print("Mix operaters:",(a==b) or (x==y))

#