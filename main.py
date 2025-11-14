print("hello world")
a = 6+7
print(a)
print(8-7)
print(9.1+2)
if 7>2:
    print("seven is greater than two")
if 7>9:
    print("True")
else:
    print("False")
x = 3
y = 3
print(x+y)
print(x*y)
print(x-y)
print(x/y)
# Doesn't Need to Print this
print('Hello')
x = 19
y = "Python"
print(type(x))    
z = 6.9
print(type(z))
print(bool(x))
x = 5
y = 1
print(bool(x+y))
z = ""
print(bool(z))
# boolian jab ture dega jab use index value milegi, agar value null h to false dega
my_age = 19
print(my_age)
# Special characters are not supported for variable
a,b,c = "30","40","50"
print(a)
print(b)
print(c)
a = "30","40","50"
print(a)
print(type(a))
# a ko array ki form me change kar diya
x=y=z = "apple"
print(x)
print(type(x))
fruits = ["apple","banana","cherry"]
x,y,z = fruits
print(y)
x=y=z = fruits
print(x)
print(type(x))
fruits = [2,4,7,8,34,51]
print(fruits)
print(type(fruits))
a = "python"
b = "is"
c = "good"
print(a,b,c)
print(a+b+c)
x = "Vaibhav"
# x ek global variable h jo function ke andar ho ya bahar kahin bhi use ho sakti h
def my_function():
    #function opening
    print("My Name is "+x)
    #action
my_function()
#function closing
print("My Name is "+x)
# ab global variable ko function ke andr rkhte h
def intro():
    global Branch
    Branch = "B.Tech AIML"
intro()
print("My Branch is "+Branch)    
#Data Types

x = 5
print(type(x))
x = "name"
print(type(x))
x = "5.6"
print(type(x))
x = 5.6
print(type(x))
x = 1j
print(type(x))
x = {"apple","banana"}
print(type(x))
x = 2j
print(type(x))
#list
my_list = ["apple","banana"]
print(my_list)
print(type(my_list))
print(len(my_list))
shopping_list = ["apple","banana","cherry"]
print(shopping_list)
print(shopping_list[0])
print(shopping_list[1])
print(shopping_list[-1])
print(shopping_list[-2])
print(shopping_list[-3])
my_list = ["apple","kiwi","banana","mango","papaya","hello"]
print(my_list[2:5])
print(my_list[-5:-2])
py_list = [0,1,2,3,4,5,6]
py_list[1]=5
print(py_list)
print("Let's Start")
veggie_list = ["Potato","Tomato","Capsicum","Lady Finger","Chilli"]
print(veggie_list[-2])
print(veggie_list[2])
print(veggie_list[-5:-1])
print(veggie_list[0:])
veggie_list.append("cucumber")
print(veggie_list)
veggie_list.insert(2,"hello")
print(veggie_list)
print(veggie_list[-2:-1])
new_list = ["apple","banana",1,3,5,7]
new_list[2:5] = ["abc"]
print(new_list)
int_list = [1,2,4,5,6]
int_list.append(7)
int_list.insert(2,3)
int_list.insert(0,"Start")
int_list.append("End")
print(int_list)
#NEW TOPIC
list01 = [1,2,3]
list02 = [4,5,6]
list01.extend(list02)
print(list01)
list03 = ["Start"]
list03.extend(list01)
print(list03)
list03.remove(6)
list03.pop(5)
list03.pop(0)
print(list03)

#TASK
task = ["Maths","Science","Commerce"]
print(task)
task.append("Physics")
print(task)
task.insert(2,"Chemistry")
print(task)
task.remove("Chemistry")
print(task)
task.pop()
print(task)
task1 = ["English","Arts"]
task.extend(task1)
print(task)
task.remove("English")
task.remove("Arts")
print(task)
task.clear()
print(task)

list_x = []
list_x.append(1)
list_x[0] = "Hello"
print(list_x)

#looplists

OP_list = [1,2,3,4,4,4,5,6]
for x in OP_list:
    print(x)

#sort
list011 = [2,4,1,5,6,9]
list011.sort()
print(list011)
list012 = [2,4,1,5,6,9]
list012.sort(reverse=True)
print(list012)
list012.sort(reverse=False)
print(list012)
#String Method
Name = "Vaibhav Gupta"
print(Name.upper())
print(Name.lower())
print(Name.strip())
print(Name.replace("Gupta","Varshney"))
print(Name.split())
#Format Strings
Company = "Apple"
Established = 1984
print(f"I work on {Company} and it is established in {Established}")
#Assignment Operators
x = 6
x += 3
print(x)
x -= 2
print(x)
x *= 4
print(x)
x /= 3
print(x)
x %= 2
print(x)
x **= 2
print(x)
x //= 2
print(x)   #har print ke baad x ki new value assign ho jaegi next operator ke liye
#Comparison Operator
a = 10
b = 20
print(a == b)#false
print(a != b)#true
print(a > b)#false
print(a < b)#true
print(a >= b)#false
print(a <= b)#true
#Logical operator
x = 5
print(x>3 and x<10)#true
print(x<3 or x<10)#true
print(not(x>10))#true

#Identity Operators
x = 5
y = x
z = 10
print(y)
print(z is y)
print(x is not y)
#SETS
WEEK = {"SUNDAY","MONDAY","TUESDAY","WEDNESDAY"}
print(WEEK)
for x in WEEK:
    print(x)
#DICTIONARY
Students = {"name":"Vaibhav","age":30,"grades":"A"}
print(Students)
Students["age"]=21
Students["city"]="Delhi"
print(Students) 
Students.pop("grades")
del Students["city"]
print(Students)
#Iterating through dictionary
for key,value in Students.items():
    print(key,":",value)  
#if and else concept
age = 29 #int(input("Enter Your Age")) #user se input lene ka code
if age>=18:
    print("You are Adult")
else:
    print("You are Minor")
age = 18
if age>18:
    print("You are Adult")
elif age == 18:
    print("You are Teen")
elif age==16:
    print("You are 16")        
else:
    print("You are Minor")

a = 15
if a >10:
    print("A is greater than 10")
if a > 20:
    print("A is greater than 20")
else:
    print("A is not greater than 20")       
#TASK
x = 97 #int(input("Enter The Value"))
if x%2 == 0:
    print("Even")
else:
    print("Odd")

#TASk
x = 20 #int(input("Enter Your Age"))
if x>=18:
    print("You are eligible for Driving")
else:
    print("You are not eligible for Driving")

#LOOPS
fruits = ["apple","banana","cherry"]
for fruit in fruits:
    print(fruit)

word = "Python"
for letter in word:
    print(letter)

for i in range(8):
    print(i)

for i in range(1,10,2):
    print(i)

for i in range (1,4):
    for j in range(1,3):
        print(f"i={i},j={j}")

#Using Break in loops 
for i in range(0,10):
    if i == 7:
        break
    print(i)     

#Using Continue in loops
for i in range(1,10):
    if i == 4:
        continue
    print(i)

#TASK
for i in range(1,21):
    print(i)

#TASK
for i in range(2,29,2):
    print(i)

#TASK
Colours = ["Red","Yellow","Orange","Blue"]
for color in Colours:
    print(color)

#TASk
for i in range(0,3):
    for j in range(1,2):
        for k in range(1,2):
            print(f"i={i},j={j},k={k}")


#FUNCTIONS
def greet():
    print("Hello Vaibhav")
greet()

def greet(name):
    print(f"Hello,{name}!")
greet("Alice")
greet("Bob")    

#Function with return value
def add(a,b):
    return a+b
result=add(5,3)
print(result)

def multiply(a,b):
    return a*b
result=multiply(7,8)
print(result)

def minus(a,b):
    return a-b
result=minus(9,1)
print(result)

def divide(a,b):
    return a/b
result=divide(22,11)
print(result)

#Function with Default Parameter
def greet(game="BGMI"):
    print(f"Let's Play {game}")
greet()

#Local Variable & Global variable
x = 10 #Global Variable

def my_func():
    y = 5 #local
    print("Inside:",x,y)
my_func()
print("Outside:",x)

#TASK
def greet():
    print("Hello!")
greet()

#TASK
def add(x,y):
    return x+y
result=add(50,21)
print(result)
    
#TASK
z = 89 #Global Variable
def game():
    m = 23 #local variable
    print("Global :",z)   

#OOPS 
class Car:
    def __init__(self,brand,color):
      self.brand = brand #Attribute
      self.color = color #Attribute
    
    def drive(self):
        print(f"{self.color} {self.brand} is driving 🚓")
car1=Car("BMW","Black")
car2=Car("Tesla","White")
car1.drive()
car2.drive()




#ARRAY
import array
numbers = array.array('i',[1,2,3,4,5])
print(numbers)


#Random Numbers in Numpy
from numpy import random
x = random.randint(100)
print(x)

x = random.rand()
print(x)
print(type(x))

# [45] #0-D array
# [1,2,3,4,5] #1-D array
# [[1,2,3,],
#  [4,5,6,]] # 2-D array

# [[[1,2,3],
#   [4,5,6]]
# [[7,8,9],
#  [10,11,12]]
# ] #3-D array


from numpy import random
x = random.randint(100,size=(5))
print(x)

from numpy import random
x = random.randint(100,size=(3,5))
print(x)

from numpy import random
x = random.randint(100,size=(2,3,4)) # 2 block, 3 rows, 4 columns
print(x)

from numpy import random
x = random.randint(100,size=(2,3,4,5)) # 2 big block, 3 small block, 4 rows, 5 columns
print(x)

#Generate Random number from array

from numpy import random
x = random.choice([4,6,10,55] , size=(2,3,5))
print(x)


#PANDAS
#SERIES
import pandas as pd
data = [10, 20, 30, 40]
s = pd.Series(data)
print(s)

#DataFrame
import pandas as pd
data = {
    "Name":["Alice","Bob","Charlie","David"],
    "Age":[24,27,22,32],
    "City":["Delhi","Mumbai","Chennai","Kolkata"]
}
df = pd.DataFrame(data)
print(df)
#From a numpy array
import pandas as pd
import numpy as np
arr = np.array([1,2,3,4,5])
s = pd.Series(arr)
print(s)
#From a Dictionary
data = {"Math":90,"Science":85,"English":78}
s = pd.Series(data)
print(s)

import pandas as pd
df = pd.read_csv("Day_01\StudentsPerformance.csv")
print(df.head()) #agar head element empty rahega to by default 5 dataset print kraega
#head ke andar jitni value daaloge utne dataset print ho jaenge csv file me se

