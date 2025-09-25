# Lists are used to store multiple items in a single variable.
# Lists are created using square brackets
# List items are ordered, changeable, and allow duplicate values.

mylist = ["apple", "banana", "cherry"]
print(mylist)
mylist[1] = "orange"
print(mylist)
mylist = ["apple", "apple", "apple", "orange", "banana"]
print(mylist)

# List Length
mylist = ["apple", "banana", "cherry"]
print(len(mylist))

# List Items - Data Types
list1 = ["apple", "banana", "cherry"]  # str
list2 = [1, 5, 7, 9, 3]                # int
list3 = [True, False, False]           # bool
list4 = ["abc", 34, True, 40, "male"]  # different

mylist = ["apple", "banana", "cherry"]
print(type(mylist))

#The list() Constructor
thislist = list(("apple", "banana", "orange", "apple"))
print(thislist)



#Python Collections (Arrays)
"""
List is a collection which is ordered and changeable. Allows duplicate members.
Tuple is a collection which is ordered and unchangeable. Allows duplicate members.
Set is a collection which is unordered, unchangeable*, and unindexed. No duplicate members.
Dictionary is a collection which is ordered** and changeable. No duplicate members.
"""


# Access Items

thislist = ["apple", "banana", "cherry"]
print(thislist[1])

thislist = ["apple", "banana", "cherry"]
print(thislist[-1])
print(thislist[-2])

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:5])
print(thislist[:4])
print(thislist[2:])
print(thislist[-4:-1])

#Check if Item Exists
thislist = ["apple", "banana", "cherry"]
if "apple" in thislist:
  print("Yes, 'apple' is in the fruits list")


# Change List Items

thislist = ["apple", "banana", "cherry"]
thislist[1] = "blackcurrant"
print(thislist)

thislist = ["apple", "banana", "orange", "mango", "pineapple", "banana"]
thislist[1:3] = ["blubbery", "peach"]
print(thislist)

thislist = ["apple", "banana", "cherry"]
thislist[1:2] = ["blackcurrant", "watermelon"]
print(thislist)

thislist = ["apple", "banana", "cherry"]
thislist[1:3] = ["watermelon"]
print(thislist)

#Insert Items
thislist = ["apple", "banana", "watermelon"]
thislist.insert(2, "orange")
print(thislist)

# Add List Items
thislist = ["apple", "banana", "watermelon"]
thislist.append("orange")
print(thislist)

thislist = ["apple", "banana", "cherry"]
thislist.insert(1, "orange")
print(thislist)

# To append elements from another list to the current list, use the extend() method.
thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(thislist)

# The extend() method does not have to append lists, you can add any iterable object (tuples, sets, dictionaries etc.).
thislist = ["apple", "banana", "cherry"]
thistuple = ("kiwi", "orange")
thislist.extend(thistuple)
print(thislist)

# Remove List Items

#The remove() method removes the specified item.
thislist=["apple", "orange", "banana"]
thislist.remove("banana")
print(thislist)

thislist = ["apple", "banana", "orange", "banana"]
thislist.remove("banana")
print(thislist)
thislist.remove("banana")
print(thislist)

# Remove Specified Index
thislist = ["apple", "orange", "banana", "mango"]
thislist.pop(1)
print(thislist)
thislist.pop(2)
print(thislist)
thislist.pop()
print(thislist)

# The del keyword also removes the specified index:
thislist = ["apple", "orange", "banana", "mango"]
del thislist[3]
print(thislist)

# The del keyword can also delete the list completely.
thislist = ["apple", "banana", "cherry"]
del thislist

# Clear the List
thislist = ["apple", "banana", "cherry"]
thislist.clear()
print(thislist)


# Loop lists
thislist = ["apple", "banana", "cherry"]
for i in thislist:
  print(i)

thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
  print(i)

# Using a While Loop
thislist = ["apple", "banana", "cherry"]
i = 0
a = len(thislist)
while i<a:
  print(thislist[i])
  i+=1

# A short hand for loop that will print all items in a list:
thislist = ["apple", "banana", "cherry"]
[print(x) for x in thislist]


# List Comprehension
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []
for x in fruits:
  if "a" in x:
    newlist.append(x)
print(newlist)

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in fruits if "a" in x]
print(newlist)
newlist = [x for x in fruits if x != "apple"]
print(newlist)
newlist = [x for x in fruits]
print(newlist)

#Iterable
#The iterable can be any iterable object, like a list, tuple, set etc.
newlist = [x for x in range(10)]
print(newlist)
newlist = [x for x in range(10) if x < 5]
print(newlist)

#Expression
newlist = [x.upper() for x in fruits]
print(newlist)

newlist=[]
for x in fruits:
  newlist.append(x.upper())
print(newlist)

newlist = ['hello' for x in fruits]
print(newlist)

newlist = [x if x != "banana" else "orange" for x in fruits]
print(newlist)


# Sort lists
# Sort List Alphanumerically
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort()
print(thislist)
  
thislist = [100, 50, 65, 82, 23]
thislist.sort()
print(thislist)

#Sort Descending
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort(reverse = True)
print(thislist)

thislist = [100, 50, 65, 82, 23]
thislist.sort(reverse = True)
print(thislist)

# Customize Sort Function
def myfunc(n):
  return abs(n - 50)
thislist = [100, 50, 65, 82, 23]
thislist.sort(key = myfunc)
print(thislist)

# Case Insensitive Sort
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort()
print(thislist)

thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort(key = str.lower)
print(thislist)

# Reverse Order
# The reverse() method reverses the current sorting order of the elements.
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.reverse()
print(thislist)
