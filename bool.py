print(10>9)
print(10==9)
print(10<9)

a=200
b=300
if a>b:
    print("a is greater than b")
else:
    print("a is less than b")

#Evaluate Values and Variables
print(bool("")) # --> false
print(bool(0))  # --> false
print(bool("hello")) # --> true
print(bool(15)) # --> true

x="hello"
y = 15
print(bool(x))
print(bool(y))

#Most Values are True
"""
Almost any value is evaluated to True if it has some sort of content.
Any string is True, except empty strings.
Any number is True, except 0.
Any list, tuple, set, and dictionary are True, except empty ones.
"""

bool("abc")
bool(123)
bool(["apple", "cherry", "banana"])

# Some Values are False
bool(False)
bool(None)
bool(0)
bool("")
bool(())
bool([])
bool({})

class myclass():
  def __len__(self):
    return 0

myobj = myclass()
print(bool(myobj))

#Functions can Return a Boolean

def myfunction():
   return True
print(myfunction())

def myFunction() :
  return True

if myFunction():
  print("YES!")
else:
  print("NO!")

x=200
print(isinstance(x, int))
print(isinstance(x, str))
