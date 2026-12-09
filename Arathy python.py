#!/usr/bin/env python
# coding: utf-8

# In[1]:


r=float(input("Enter the radius"))
area=3.14*r*r
print(area)


# In[1]:


a=int(input("Enter 1st num"))
b=int(input("Enter 2nd num"))
c=int(input("Enter 3rd num"))
if(a>b):
    if(a>c):
        print(a,"is big")
    
    else:
        print(c,"is big")
    

else:
    if(b>c):
        print(b,"is big")
    
    else:
        print(c,"is big")
    


# In[6]:


num=input("Enter a number")
a=num*2
b=num*3
n=int(num)
nn=int(a)                                                                                                                                         
nnn=int(b)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               
sum=n+nn+nnn
print(sum)


# In[4]:


n=int(input("Enter num"))
nn=n*11
nnn=n*111
sum=n+nn+nnn
print(sum)


# In[5]:


import math
a=int(input("Enter 1st number"))
b=int(input("Enter 2nd number"))
print("GCD =",math.gcd(a,b))                                                                                                                           


# In[1]:


l=[1,2,3,4,5]
print(l)


# In[4]:


l=[]
for i in range(5):
    n=int(input(""))
    l.append(n)
print(l)


# In[6]:


days=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]
print(days[4])


# n="5"
# a=n*2
# b=n*3
# s=n+a+b

# In[9]:


n="5"
a=n*2
b=n*3
int(n)
s=n+a+b                                                                
print(s)


# In[10]:


inte=[1,2,3,4,5,6,7,8,9]
odd=[]
for i in inte:
    if i%2!=0:
        odd.append(i)
print(odd)


# In[1]:


new=[]
a=int(input("Enter the limit"))
for i in range(a):
    n=int(input("Enter the num"))
    if n<100:
        new.append(n)
    else:
        new.append('over')
print(new)                
        


# l=[1,2,4,6]
# 
# 

# In[3]:


l1=[1,4,3]
l2=[3,5,2]
if len(l1)==len(l2):
    print("Same length")
else:
    print("Different length")
if sum(l1)==sum(l2):
    print("Same sum")
else:
    print("Different sum")
same=set(l1).intersection(set(l2))
if same:
    print("value occur in both lists")
else:
    print("No value occur")


# In[2]:


def hello(a):
    print(a)
a=input("Enter value")
hello(a)


# In[6]:


name=input("Enter your name ")
def hello():
    print("Hello",name)
hello()


# In[1]:


def num(a,b,c):
    sum=a+b+c
    product=a*b*c
    print("Sum= ",sum,"\n Product= ",product)
a=int(input("Enter the a num"))
b=int(input("Enter the a num"))
c=int(input("Enter the a num"))
num(a,b,c)


# In[17]:


y=int(input("Enter a year"))
if (y%4==0 and y%100!=0)or(y%400==0):
    print("it is a leap year")
else:
    print("it is not a leap year")


# In[ ]:


def year(start,end):
    for y in range(start,end+1):
        if (y%4==0 and y%100!=0)or(y%400==0):
            print(y,"leap year")
        
start=int(input("Enter the year"))
end=int(input("Enter the year"))
year(start,end)


# In[2]:


num=[1,-2,3,-4,5,-6]
positive=[]
for i in num:
    if i>0:
        positive.append(i)
print(positive)


# In[11]:


squares=[]
n=int(input("Enter the num"))
for i in range(1,n+1):
    s=i**2
    squares.append(s)
print(squares)


# In[1]:


w=input("Enter the string ")
vowel=[]
for i in w:
    for char in i:
        if char in 'aeiouAEIOU':
            vowel.append(char)
print(vowel)


# In[1]:


w=input("Enter a string")
ordinal=[]
for i in  w:
    for char in i:
        o=ord(char)
        ordinal.append(o)
print(ordinal)


# In[7]:


a=input("Enter a string")
c=a.count('a')
print(c)


# In[19]:


w="onionion"
f=w[0]
r=f+w[1:].replace(f,'$')

print(r)


# In[21]:


l=[]
n=int(input("Total elements"))
for i in range(1,n+1):
    ele=int(input("Enter the elements"))
    l.append(ele)
sq=[i**2 for i in l]    
print(l)
print(sq)


# In[22]:


w=input("Enter a string")
vow=[char for char in w if char in'aeiouAEIOU']
print(vow)


# In[25]:


w=input("Enter a string")
ordinal=[ord(i) for i in w]
print(ordinal)


# In[28]:


num=[-1,2,-3,4,-5,6]
positive=[i for i in num if i>0]
print(positive)


# In[7]:


a="arathy"
c=a.count('a')
print(c)


# In[6]:


a=input("Enter a string\t")
b=a[1:-1]
c=a[-1]
d=a[0]
print(c+b+d)


# In[16]:


a=input("enter a string")
for i in a:
    c=a.count(i)   
    print(i,"=",c)


# In[2]:


#5. String  and  dictionary operations  
#j. Sort dictionary in ascending and descending order.
d={2:'red',3:'blue',1:'apple'}
print("Ascending order: ")
d1=dict(sorted(d.items()))
print(d1)
print("Descending order")
d2=dict(sorted(d.items(),reverse=True))
print(d2)


# In[65]:


# e. Count the occurrences of each word in a line of text. 
a=input("Enter the string")

print(a)
b=a.split(' ')
a=[]
c=0
for e in b:
    if e not in a:
        a.append(e)
        c=1
        
        
    else:
        c+=1
    print(e,"=",c)


# In[4]:


# e. Count the occurrences of each word in a line of text. 
text=input("Enter a sentece")
words=text.split()
count={}
for w in words:
    if w in count:
        count[w]+=1
    else:
        count[w]=1
print(count)


# In[5]:


#d. Accept a file name from user and print extension of that. 
a=input("Enter a filename")
s=a.split('.')[-1]
print("Extension of the file is : ",s)


# In[8]:


# g. Print out all colors from color-list1 not contained in color-list2. 
list1=['blue','green','yellow']
list2=['red','black','blue']
l=set(list1)-set(list2)
print(l)


# In[12]:


#f. Create a list of colors from comma-separated color names entered by user. Display first and last colors. 
l=input("enter colours separated with comma: ").split(',')
print(l[0],l[-1])


# In[2]:


#5. String  and  dictionary operations  
#h. Create a single string separated with space from two strings by swapping the character at position 1. 

a=input("enter the first string:")
b=input("enter the second string:")
s=b[0]+a[1:]
s1=a[0]+b[1:]
print(s,'\t',s1)


# In[4]:


#5. String  and  dictionary operations 
#i. To store and display the contents of a directory. 

d={}
n=int(input("enter the number of terms"))
for i in range(n):
    key=int(input("enter the key: "))
    value=input("enter the value: ")
    d[key]=value
print("Dictionary: ",d)


# In[5]:


#5. String  and  dictionary operations  
#j. Sort dictionary in ascending and descending order.
d={2:'Banana',3:'orange',1:'Apple'}
print("Ascending order")
for i in sorted(d):
    print(i,d[i])
print("Descending order")
for i in sorted(d,reverse=True):
    print(i,d[i])


# In[2]:


#5. String  and  dictionary operations 
#k. Merge two dictionaries.
d1={1:'Apple',2:'Banana',3:'Orange'}
d2={4:'Avacado',5:'Blueberry',6:'Mulberry'}
d1.update(d2)
print(d1)


# In[3]:


#6. Loop programs 
#a. Program to find the factorial of a number
n=int(input("Enter the number"))
f=1
for i in range(1,n+1):
    f=f*i
print("Factorial",f)


# In[5]:


#6. Loop programs  
#b. Generate Fibonacci series of N terms 
n=int(input("Enter the number of terms"))
t1=0
t2=1
for i in range(n):
    print(t1,end=" ")
    fib=t1+t2
    t1=t2
    t2=fib


# In[1]:


#6. Loop programs  
#c. Find the sum of all items in a list 
l=[]
n=int(input("Enter the no.of terms"))
for i in range(n):
    m=int(input("Enter the numbers"))
    l.append(m)
    c=0
for j in l:
    c+=j
print("Sum of items in list : ",c)


# In[45]:


#6. Loop programs 
# d. Generate a list of four digit numbers in a given range with all their digits even and the number is a perfect square.

for i in range(32,100):
    s=i*i
    ss=str(s)
    f=0
    for j in ss:
        
        if int(j)%2!=0:
            f=1
    if f==0:
        print(s)
    


# In[75]:


#6. Loop programs 
# e. Display the given pyramid with step number accepted from user.Eg: N=4 
# 1 
# 2 4 
# 3 6 9 
# 4 8 12 16

n=int(input("Enter the number"))
for i in range(1,n):
    for j in range(1,i+1):
        print(i*j,end=" ")
    print()


# In[71]:


#6. Loop programs 
# f. Count the number of characters (character frequency) in a string.
n=input("enter a string: ")
c=0
for i in n:
    c+=1
print(c)
    


# In[7]:


# 6. Loop programs 
#  g. Add ‘ing’ at the end of a given string. If it already ends with ‘ing’, then add ‘ly’

s=input("Enter a string : ")
if s.endswith("ing"):
    s=s+'ly'
else:
    s=s+'ing'
print(s)


# In[9]:


#6. Loop programs  
#h. Accept a list of words and return length of longest word. 
s = ['Welcome','hai', 'hello']
m = 0
for i in s:
    l = len(i)
    if l > m:
        m = l
print(m)


# In[8]:


#6. Loop programs 
# i. Construct following pattern using nested loop 
# * 
# * * 
# * * * 
# * * * * 
# * * * 
# * * 
# * 
for i in range(1,6):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
for i in  range(4,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()


# In[22]:


#6. Loop programs  
#j.Generate all factors of a number. 
i=1
n=int(input("Enter a number"))
for i in range(1,n+1):
    if n%i==0:
        print(i)


# In[30]:


#7.  Lambda functions 
#a. Program to find square of a number using lambda Function 
a=int(input("Enter a number"))
s=lambda a:a*a
print(s(a))


# In[46]:


#7.  Lambda functions
#b.  Write lambda functions to find area of square, rectangle and triangle.
sq=lambda a:a*a
r=lambda l,b:l*b
t=lambda b,h:0.5*b*h
a=int(input("Enter a number"))
print("Area of square",sq(a))
l=int(input("Enter a number"))
b=int(input("Enter a number"))
print("Area of rectangle",r(l,b))
h=int(input("Enter a number"))

print("Area of triangle. ",t(b,h))


# In[43]:


# 8.  Regular Expressions (CO5) 
#a. Write a Python program that matches a word at the beginning of a string. 
import re
s=input("Enter a string")
word=input("Enter the string")
if re.match(word,s):
    print("Match found")
else:
    print("Match not found")


# In[6]:


#8.  Regular Expressions (CO5) 
#b. Write a Python function to find and return all numbers/digits present in a given sentence.
import re
s=input("Enter the string ")
n=re.findall('\d',s)
print(n)
        


# In[14]:


#8.  Regular Expressions (CO5) 
# c. Write a Python program to check if a string matches a pattern that has an a followed by zero or more b’s. 
import re
pattern = r'ab*'
string = input("Enter a string: ")
if re.fullmatch(pattern, string):
    print("String matches the pattern.")
else:
    print("String does not match the pattern.")


# In[18]:


#9. Class operations  
#a. Create Rectangle class with attributes length and breadth and methods to find area and perimeter. Compare two Rectangle objects by their area. 
class Rectangle: 
    def __init__(self, l, b):
        self.l=l
        self.b=b 
    def area(self):
        return self.l*self.b
    def perimeter(self):
        return 2*(self.l+self.b)
r1=Rectangle(10,5)
r2=Rectangle(4,8)
print("Area of first rectangle",r1.area())
print("Perimeter of the Rectangle is",r1.perimeter())
print("Area of second rectangle",r2.area())
if r1.area()>r2.area():
    print("The first rectangle has greater area")
else:
    print("The second rectangle has greater area")
        


# In[19]:


#9. Class operations  
#b. Create a Bank account with members account number, name, type of account and balance. 
class BankAccount:
    def __init__(self):
        self.accountNumber=int(input("Enter Account Number: "))
        self.name=input("Enter Name: ")
        self.accountType=input("Enter Type of Account: ")
        self.balance=float(input("Enter Balance: "))
    def display(self):
        print("\n--- Bank Account Details ---")
        print("Account Number:",self.accountNumber)
        print("Name:",self.name)
        print("Type of Account:",self.accountType)
        print("Balance:",self.balance)
b = BankAccount()
b.display()


# In[20]:


#9. Class operations
#c. Write constructor and methods to deposit at the bank and withdraw an amount from the bank.
class BankAccount:
    def __init__(self):
        self.accountNumber=int(input("Enter Account Number: "))
        self.name=input("Enter Name: ")
        self.balance=float(input("Enter Initial Balance: "))
    def deposit(self):
        amount=float(input("\nEnter amount to deposit: "))
        self.balance+=amount
        print("Amount deposited successfully.")
    def withdraw(self):
        amount=float(input("\nEnter amount to withdraw: "))
        if amount<=self.balance:
            self.balance-=amount
            print("Amount withdrawn successfully.")
        else:
            print("Insufficient balance.")
    def display(self):
        print("\n--- Account Details ---")
        print("Account Number:",self.accountNumber)
        print("Name:",self.name)
        print("Balance:",self.balance)
b = BankAccount()
b.display()
b.deposit()
b.withdraw()


# In[21]:


#9. Class operations
#c. Write constructor and methods to deposit at the bank and withdraw an amount from the bank.
class BankAccount:
    def __init__(self):
        self.accountNumber=int(input("Enter Account Number: "))
        self.name=input("Enter Name: ")
        self.balance=float(input("Enter Initial Balance: "))
    def deposit(self):
        amount=float(input("Enter amount to deposit: "))
        self.balance+=amount
        print("Amount deposited successfully.")
    def withdraw(self):
        amount=float(input("Enter amount to withdraw: "))
        if amount<=self.balance:
            self.balance-=amount
            print("Amount withdrawn successfully.")
        else:
            print("Insufficient balance.")
    def display(self):
        print("\n--- Account Details ---")
        print("Account Number:", self.accountNumber)
        print("Name:", self.name)
        print("Balance:", self.balance)
b = BankAccount()
while True:
    print("\n--- BANK MENU ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Display Details")
    print("4. Exit")
    choice=int(input("Enter your choice: "))
    if choice==1:
        b.deposit()
    elif choice==2:
        b.withdraw()
    elif choice==3:
        b.display()
    elif choice==4:
        print("Thank you for using our bank!")
        break
    else:
        print("Invalid choice. Please try again.")


# In[2]:


#9. Class operations
#d. Create a class Rectangle with private attributes length and width. Overload ‘<’ operator to compare the area of 2 rectangles. 
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        return self.length * self.width
    def lt(self, other):
        return self.area() < other.area()
r1 = Rectangle(10,5)
r2 = Rectangle(8,4)
if r1.lt(r2):
    print("Rectangle 1 has smaller area")
else:
    print("Rectangle 2 has smaller area")


# In[11]:


#9. Class operations  
#e. Create a class Time with private attributes hour, minute and second. Overload ‘+’ operator to find sum of 2 time. 
class Time:
    def __init__(self,h,m,s):
        self.hour=h
        self.minute=m
        self.second=s
    def add(self,t):
        s=self.second+t.second
        m=self.minute+t.minute + s // 60
        h=self.hour+t.hour + m // 60
        return Time(h,m % 60,s % 60)
    def display(self):
        print(self.hour,":",self.minute,":",self.second)
t1=Time(2,45,50)
t2=Time(3,20,30)
t3=t1.add(t2)
t3.display()


# In[2]:


#9. Class operations  
#f. Create a class Publisher (name). Derive class Book from Publisher with attributes title and author. 
#Derive class Python from Book with attributes price and no_of_pages. Write a  program   that displays 
#information about a Python book. Use base class constructor invocation and  method overriding. 
class Publisher:
    def __init__(self,name):
        self.name=name
    def display(self):
        print("Publisher: ",self.name)
class Book(Publisher):
    def __init__(self,name,title,author):
        super().__init__(name)
        self.title=title
        self.author=author
    def display(self):
        super().display()
        print("Title: ",self.title)
        print("Author: ",self.author)
class Python(Book):
    def __init__(self,name,title,author,price,pages):
        super().__init__(name,title,author)
        self.price=price
        self.pages=pages
    def display(self):
        super().display()
        print("Price: ",self.price)
        print("Pages: ",self.pages)
p=Python("RST","Python Programming","Guido",500,350)
p.display()
        


# In[10]:


#10.File operations 
#a. Write a Python program to read a file line by line and store it into a list.
f = open("sample", "r") 
li=[]
for l in f:
    li.append(l.strip())
f.close()
print("List of lines")
print(l)


# In[9]:


#10.File operations  
#b. Python program to copy odd lines of one file to other 
f1=open("sample","r")
f2=open("data","w")
lines=f1.readlines()
for i in range(len(lines)):
    if i%2==0:
        f2.write(lines[i])
        f1.close()
f2.close()
print("Successfully copied")


# In[20]:


#10.File operations
#c. Write a Python program to read each row from a given csv file and print a list of strings.
import csv
with open("s.csv", "r") as f:
    re = csv.reader(f) #automatically returns it as a list of strings.
    for row in re:
        print(row)


# In[19]:


#10.File operations
#d. Write a Python program to read specific columns of a given CSV file and print the content of the columns. 
import csv
with open("s.csv", "r") as f:
    re = csv.reader(f)
    header = next(re)
    name = header.index("Name")
    course = header.index("Course")
    print("Name\tCourse")
    for row in re:
        print(row[name], "\t", row[course])


# In[33]:


#11. Write a Python program to write a Python dictionary to a csv file. After writing the CSV file 
#read the CSV file and display the content. 
import csv
data = [
{'Name':'Anu','Age':20,'Course':'BCA'},
{'Name':'Ravi','Age':21,'Course':'BSc'},
{'Name':'Meera','Age':19,'Course':'BBA'}
]
with open("sw.csv", "w") as f:
    fnames = ['Name', 'Age', 'Course']
    wr = csv.DictWriter(f, fieldnames=fnames)
    wr.writeheader()
    wr.writerows(data)
print("successfully written")
with open("sw.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(dict(row))


# In[21]:


for i in range(1,6):
    for j in range(i):
        print(chr(64+i),end=" ")
    print()


# In[36]:


for i in range(1,6):
    for j in range(i):
        print(chr(97+j),end=" ")
    print()


# In[25]:


for i in range(5,0,-1):
    for j in range(1,i+1):
        print(chr(64+i),end=" ")
    print()


# In[26]:


for i in range(5,0,-1):
    for j in range(1,i+1):
        print(chr(64+j),end=" ")
    print()


# In[28]:


for i in range(1,6):
    for j in range(5,0,-1):
         print(chr(64+i),end=" ")
    print()


# In[35]:


for i in range(1,n+1):
    for j in range(i,0,-1):
         print(chr(64+j),end=" ")
    print()


# In[ ]:





# In[ ]:




