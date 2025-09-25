# Python Arithmetic Operators
x = 10
y = 2
print(x+y)
print(x-y)
print(x*y)
print(x/y)
print(x//y)
print(x%y)
print(x**y)

#Python Assignment Operators
a=5
a+=5
print(a)
a-=5
print(a)
a*=5
print(a)
a/=5
print(a)
a%=5
print(a)
a//=5
print(a)

b=3
b**=2
print(b)
b&=2
print(b)
b|=3
print(b)
b^=3
print(b)
b>>=3
print(b)
b<<=3
print(b)
print(x:=3) # x=3 --> print(x)

# Python Comparison Operators
x = 100
y = 200
print(x==y)
print(x!=y)
print(x>y)
print(x<y)
print(x<=y)
print(x>=y)

#Python Logical Operators
print(x>50 and x>60)
print(x>50 and x<70)
print(x>50 or x>60)
print(x>50 or x<70)
print(x<20 or x<30)
print(not(x<20 and x<30))
print(not(x>50 and x>70))

#Python Identity Operators
x=20
y=30
print(x is y)
print(x is not y)

x="hello"
y="world"
print(x is y)
x="hello"
y="hello"
print(x is y)

#Python Membership Operators
x = "hello"
y = "ll"
print(y in x)
print(y not in x)
x = 100
y = [10, 20, 30, 40, 50]
print(x in y)
print(x not in y)

#Python Bitwise Operators
x = 10
y = 7
print(x&y)
print(x|y)
print(x^y)
print(~x)
print(~y)
print(x>>2)
print(x<<2)

#Operator Precedence
print((6 + 3) - (6 + 3))
print(100 + 5 * 3)
