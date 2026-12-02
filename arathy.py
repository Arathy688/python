#!/usr/bin/env python
# coding: utf-8

# In[1]:


r=float(input("Enter the radius :"))
area=3.14*r*r
print("Radius :",area)


# In[8]:


a=int(input("enter first number :"))
b=int(input("enter second number :"))
c=int(input("enter third number :"))
if a>b and a>c:
    print("a is greatest")
elif b>c:
    print("b is greatest")
else :
    print("c is greatest")


# In[11]:


n=int(input("enter a number :"))
num1=n*11
num2=n*111
sum=n+num1+num2
print("sum :",sum)


# a="hai"
# type(a),id(a)

# In[16]:


a="hai"
print(type(a),id(a))


# In[24]:


print("hello\n\tgood\n\t\tmorning")  


# In[25]:


print(n=1)


# In[28]:


name="Anakha S B"
print(name)
DOB="19.06.2004"
print(DOB)


# In[29]:


print(8+9)


# In[30]:


print(5.4,"hai",8.5,15.0/3)


# In[31]:


print(6+4*10)


# In[32]:


print((6+4)*10)


# In[33]:


print('good'+'morning')


# In[34]:


print('good','morning')


# In[35]:


print("good" "morning")


# In[37]:


A=10
B=3
C=A+B
print(C)


# In[38]:


print(A*10)


# In[39]:


cp=float(input("Enter the cost price :"))
profit=float(input("Enter the profit :"))
sp=cp+profit
print("selling price :",sp)


# In[42]:


a=10
a**2,a**3,a**4


# In[44]:


A=15
B=4
A/B,A//B


# In[46]:


a=10
b=5
a,b=b,a
print(a,b)


# In[47]:


x,y=2,6
x,y=y,x+2
print(x,y)


# In[50]:


Name="Manu"
age=15
print(f"{Name} you are {age} now")


# In[56]:


a=False
print(type(a))


# In[62]:


p=10
q=20


# In[64]:


print("My name is," Name)


# In[69]:


Num=input("enter number")
Result=Num*2
print(result)


# In[67]:


Num=int(input("enter number"))
Result=Num * 2


# In[75]:


p=10
q=20
q+=p+q**2
print (q)


# In[ ]:


import math
a=int(input("enter first number: "))
b=int(input("enter second number: "))
print("GCD=",math.gcd(a,b))


# In[ ]:


import math
a=int(input("enter first number"))
b=int(input("enter second number"))
print("GCD=",math.gcd(a,b))


# In[ ]:


import math
a=int(input("enter first number"))
b=int(input("enter second number"))
print("GCD=",math.gcd(a,b))


# In[1]:


import math
a=int(input("enter first number"))
b=int(input("enter second number"))
print("GCD=",math.gcd(a,b))


# In[2]:


L=[]
for i in range(5):
    n=int(input("enter the number"))
    L.append(n)
    print(L)


# In[3]:


Days=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]
print(Days[4])


# In[5]:


int=[1,2,3,4,5,6,7,8,9,10,11]
odd=[]
for i in int:
    if i%2!=0:
        odd.append(i)
print(odd)


# In[1]:


new=[]
a=int(input("enter the limit"))
for i in range(a):
    n=int(input("enter a number"))
    if n<100:
        new.append(n)
    else:
        new.append('over')
print(new)        


# qw

# In[4]:


l1=[2,5,6]
l2=[1,2,3]
if len(l1)==len(l2):
    print("same length")
else:
    print("different length")
if sum(l1)==sum(l2):
    print("same sum")
else:
    print("different sum")
same=set(l1).intersection(set(l2))
if same:
    print("value occur in both lists")
else:
    print("value not occur in both lists")
    


# In[14]:


def hello(a):
    print(a)
a=input("enter the value")   
hello(a)    


# In[8]:


name=input("Enter your name ")
def hello():
    print("Hello",name)
hello()    


# In[11]:


def num(a,b,c):
    sum=a+b+c
    product=a*b*c
    print("Sum=",sum,"\nProduct=",product)
a=int(input("enter a num"))
b=int(input("enter a num"))
c=int(input("enter a num"))
num(a,b,c)    


# In[1]:


def year(start,end):
    for y in range(start,end+1):
        if(y%4==0 and y%100!=0)or (y%400==0):
            print(y,"leap year")
start=int(input("Enter the year"))
end=int(input("Enter the year"))
year(start,end)


# In[2]:


num=[1,2,-5,9,-7,4,-3]
positive=[]
for i in num:
    if i>0:
        positive.append(i)
print(positive)


# In[3]:


squares=[]
n=int(input("Enter the num"))
for i in range(1,n+1):
    s=i**2
    squares.append(s)
print(squares)    


# In[7]:


w=input("enter the word")
vowels=[]
for i in w:
    if (i==a,and i==e):
        vowel.append(i)
print(vowel)        


# In[8]:


w=input("Enter the word")
vowels=[]
for i in w:
    if                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            
    vowel.append(i)
print(vowel)    


# In[ ]:


w=input("Enter a word :")
ordinal=[]
for i in w:
    for char in i:
        o=ord(char)
    print(o)    


# In[1]:


w=input("Enter a word :")
ordinal=[]
for i in w:
    for char in i:
        o=ord(char)
        ordinal.append(o)
print(ordinal)    


# In[5]:


w=input("Enter the string")
vowel=[]
for i in w:
    for char in i:
        if char in'aeiouAEIOU':
            vowel.append(char)
print(vowel)            
      


# In[8]:


print("a")


# In[3]:


a=input("enter a name :")
ch=input("enter character")
c=a.count(ch)
print(c)


# In[4]:


l=[]
n=int(input("total elements"))
for i in range(1,n+1):
    ele=int(input("enter elements"))
    l.append(ele)
sq=[i**2 for i in l]
print(l)
print(sq)
    
    


# In[5]:


w=input("enter the string")
vow=[char for char in w if char in 'aeiouAEIOU']
print(vow)


# In[6]:


num=[1,2,-5,9,-7,4,3]
positive=[i for i in num if i>0]
print(positive)


# In[7]:


w=input("enter a word :")
ordinal=[ord(i) for i in w]
print(ordinal)


# In[8]:


w="onionion"
f=w[0]
r=f+w[1:].replace(f,'$')
print(r)


# In[5]:


a=input("enter a string :")
b=a[1:-1]
c=a[-1]
d=a[0]
print(c+b+d)


# In[6]:


l=[]
a=int(input("total elements"))
for i in range(1,a+1):
    ele=int(input("enter the elements"))
    l.append(ele)
print(l)    


# In[13]:


n=input("enter a file name :")
rfind=(".")
extension=(rfind("."))
print(extension)


# In[15]:


a=input("Enter a string")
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


# In[25]:


a=input("enter a file name :")
s=a.split('.')[-1]
print("extension of the file :",s)


# In[26]:


list1=["violet","blue","green","yellow"]
list2=["black","blue","green"]
l=set(list1)-set(list2)
print(l)


# In[28]:


l=input("Enter colors separated with comma : ").split(',')
print(l[0],l[-1])


# In[1]:


a=input("Enter first string :")
b=input("Enter second string :")
s=b[0]+a[1:]
s1=a[0]+b[1:]
print(s,'\t',s1)


# In[4]:


d={}
n=int(input("Enter the number of terms :"))
for i in range(n):
    key=int(input("Enter the key :"))
    value=input("Enter the value :")
    d[key]=value
print("Dictionary :",d)    


# In[5]:


d={2:'red',3:'blue',1:'apple'}
print("Ascending order")
for i in sorted(d):
    print(i,d[i])
print("Descending order")
for i in sorted(d,reverse=True):
    print(i,d[i])


# In[6]:


d1={1:'Apple',2:'Banana',3:'Orange'}
d2={4:'Avacado',5:'Blueberry',6:'Mulberry'}
d1.update(d2)
print(d1)


# In[8]:


n=int(input("Enter the number"))
f=1
for i in range(1,n+1):
    f=f*i
print("Factorial",f)    


# In[2]:


n=int(input("Enter the number"))
t1=0
t2=1
for i in range(n):
    print(t1,end=" ")
    fib=t1+t2
    t1=t2
    t2=fib


# In[5]:


l=[]
n=int(input("Enter the number of terms"))
for i in range(n):
    m=int(input("Enter the numbers"))
    l.append(m)
    c=0
for j in l:
        c+=j
        print("test")
print("sum of items in list :",c)


# In[3]:


for i in range(32,100):
    s=i*i
    ss=str(s)
    f=0
    for j in ss:
        if int(j)%2!=0:
            f=1
    if f==0:
        print(s)


# In[10]:


n=int(input("Enter the numbers"))
for i in range(1,n):
    for j in range(1,i+1):
        print(i*j,end=" ")
    print()   


# In[11]:


for i in range(1,5):
    for j in range(1,i+1):
        print("*",end= " ")
    print()
for i in range(3,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
    
    


# In[4]:


a=input("Enter a string :")
for i in a:
    c=a.count(i)
    print(i,"=",c)
    


# In[8]:


s=['hai','hello','morning']
m=0
for i in s:
    l=len(i)
    if l>m:
        m=l
print(m)    


# In[7]:





# In[27]:


a=int(input("Enter a number"))
s=lambda b: b*b
print(s(a))


# In[5]:


sq=lambda a: a*a
r=lambda l,b: l*b
t=lambda b,h:0.5*b*h
a=int(input("Enter a number"))
print("Area of square:",sq(a))
l=int(input("Enter a number"))
b=int(input("Enter a number"))
print("Area of rectangle:",r(l,b))
h=int(input("Enter a number"))
print("Area of triangle",t(b,h))


# In[32]:





# In[33]:


a=int(input("Enter a number"))
s=lambda b: b*b
print(s(a))


# In[42]:


s=input("enter a string")
a=[]
a.append(' ing ' + [-1])

  


# In[44]:





# In[4]:


s=input("Enter a string : ")
if s.endswith("ing"):
    s=s+'ly'
else:
    s=s+'ing'
print(s)


# In[8]:


import re
s=input("Enter the string")
word=input("Enter the string")
if re.match(word,s):
    print("Match found")
else:
    print("Match not found")
    


# In[10]:


import re
s=input("Enter the string")
n=re.findall('\d',s)
print(n)


# In[19]:


import re
pattern= r'ab*'
string=input("Enter a string")
if re.fullmatch(pattern,string):
    print("String matches the pattern.")
else:
    print("String does not match the pattern.")


# In[16]:


#9. Class operations  
 #a. Create Rectangle class with attributes length and breadth and methods to find area and perimeter. Compare two Rectangle objects by their area. 
class Rectangle:
    def __init__(self, length, breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        return self.length*self.breadth
    def perimeter(self):
        return 2*(self.length+self.breadth)
    def compare(self, other):
        if self.area()>other.area():
            print("First rectangle has greater area")
        elif self.area()<other.area():
            print("Second rectangle has greater area")
        else:
            print("Both rectangles have equal area")
r1 = Rectangle(10, 5)
r2 = Rectangle(8, 6)
print("Rectangle 1 Area:", r1.area())
print("Rectangle 1 Perimeter:", r1.perimeter())
print("Rectangle 2 Area:", r2.area())
r1.compare(r2)


# In[21]:


#b. Create a Bank account with members account number, name, type of account and balance. 
class BankAccount:
    def __init__(self):
        self.acc_no =int(input("Enter account number: "))
        self.name =input("Enter name: ")
        self.acc_type =input("Enter account type: ")
        self.balance =float(input("Enter balance: "))
    def display(self):
        print("\n---Bank Account Details---")
        print("Account number:", self.acc_no)
        print("Name", self.name)
        print("Type of account:",self.acc_type)
        print("Balance: ",self.balance)
b=BankAccount()
b.display()


# In[2]:


#c. Write constructor and methods to deposit at the bank and withdraw an amount from the bank
class Bank:
    def __init__(self):
        self.acc_no=int(input("Enter account number: "))
        self.name=input("Enter account holder name: ")
        self.balance=float(input("Enter initial balance: "))
    def deposit(self):
        amt=float(input("Enter amount to deposit: "))
        if amt>0:
            self.balance+=amt
            print("Amount deposited successfully")
        else:
            print("Invalid amount")
    def withdraw(self):
        amt=float(input("Enter amount to withdraw: "))
        if 0<amt<=self.balance:
            self.balance -= amt
            print("Amount withdrawn successfully")
        else:
            print("Insufficient balance or invalid amount")
    def display(self):
        print("\n---Account Details---")
        print("Account Number:", self.acc_no)
        print("Name:", self.name)
        print("Balance:", self.balance)
b=Bank()
while True:
    print("\n---Bank Menu---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Display")
    print("4. Exit")
    choice=int(input("Enter your choice: "))
    if choice==1:
        b.deposit()
    elif choice==2:
        b.withdraw()
    elif choice==3:
        b.display()
    elif choice==4:
        print("Thank you!")
        break
    else:
        print("Invalid choice")


# In[12]:


#d. Create a class Rectangle with private attributes length and width. Overload ‘<’ operator to compare the area of 2 rectangles. 
class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        return self.length*self.width
    def __lt__(self,other):
        return self.area()<other.area()
r1=Rectangle(12,4)
r2=Rectangle(4,5)
if r1<r2:
    print("Rectangle 1 has smaller area")
else: 
    print("Rectangle 2 has smaller area")
    


# In[18]:


#e. Create a class Time with private attributes hour, minute and second. Overload ‘+’ operator to find sum of 2 time. 
class Time:
    def __init__(self,h,m,s):
        self.h=h
        self.m=m
        self.s=s
    def add(self,other):
        sec=self.s+other.s
        minute=self.m+other.m
        hour=self.h+other.h
        minute=minute+sec//60
        sec=sec%60
        hour=hour+minute//60
        minute=minute%60
        return Time(hour,minute,sec)
    def display(self):
        print(self.h,":",self.m,":",self.s)
t1=Time(2,45,50)
t2=Time(3,30,25)
t3=t1.add(t2)
print("First Time:")
t1.display()
print("Second Time:")
t2.display()
print("Total Time:")
t3.display()


# In[1]:


#f. Create a class Publisher (name). Derive class Book from Publisher with attributes title and author. Derive class Python from Book with attributes price and no_of_pages. Write a  program   that displays information about a Python book. Use base class constructor invocation and  method overriding.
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
        print("Price :",self.price)
        print("Pages :",self.pages)
p=Python("RST","Python programming","Guido",500,350)
p.display()
        
     


# In[ ]:





# In[5]:


d = {2: 'red', 3: 'blue', 1: 'apple'}
print("Ascending order")
d1 = dict(sorted(d.items()))
print(d1)
print("Descending order")
d2 = dict(sorted(d.items(), reverse=True))
print(d2)


# In[6]:


#10.File operations a. Write a Python program to read a file line by line and store it into a list.
f=open("sample.txt","r")
lines=[]
for line in f:
    lines.append(line.strip())
f.close()
print("List of lines:")
print(lines)


# In[3]:


#b. Python program to copy odd lines of one file to other 
f1=open("sample.txt","r")
f2=open("output.txt","w")
lines=f1.readlines()
for i in range(len(lines)):
    if i%2==0:
        f2.write(lines[i])
        f1.close()
f2.close()
print("Odd lines copied successfully")


# In[5]:


# c. Write a Python program to read each row from a given csv file and print a list of strings. 
import csv
with open("s.csv","r")as file:
    reader=csv.reader(file)
    for row in reader:
        print(row)


# In[11]:


a=10
b=10
c=a+b
print(c)


# In[12]:


a=10
b=10
c+=a+b
print(c)


# In[8]:


#d. Write a Python program to read specific columns of a given CSV file and print the content of the columns.
import csv
with open("s.csv","r") as f:
    re=csv.reader(f)
    header=next(re)
    name=header.index("Name")
    course=header.index("Course")
    print("Name\tCourse")
    for row in re:
        print(row[name],"\t",row[course])


# In[12]:


#11. Write a Python program to write a Python dictionary to a csv file. After writing the CSV file read the CSV file and display the content.
import csv
data=[
{'Name':'Anu','Age':20,'Course':'MCA'},
{'Name':'Ramu','Age':21,'Course':'MCA'},
{'Name':'Ammu','Age':22,'Course':'MCA'}
]
with open("sw.csv","w",newline="")as f:
    fnames=['Name','Age','Course']
    wr=csv.DictWriter(f,fieldnames=fnames)
    wr.writeheader()
    wr.writerows(data)
print("Successfully written")
with open("sw.csv","r",newline="")as f:
    reader=csv.DictReader(f)
    for row in reader:
        print(dict(row))
    


# In[10]:


class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        return(self.length * self.width)
    def perimeter(self):
        return 2*(self.length+self.width)
    
r1=Rectangle(10,5)
r2=Rectangle(2,3)


# In[3]:


class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        return(self.length * self.width)
    def perimeter(self):
        return 2*(self.length+self.width)
    
r1=Rectangle(10,5)
r2=Rectangle(2,3)


# In[ ]:





# In[ ]:





# In[20]:


class Rectangle:
    def __init__(self, length, breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        return self.length*self.breadth
    def perimeter(self):
        return 2*(self.length+self.breadth)
    def compare(self, other):
        if self.area()>other.area():
            print("First rectangle has greater area")
        elif self.area()<other.area():
            print("Second rectangle has greater area")
        else:
            print("Both rectangles have equal area")
r1 = Rectangle(6, 8)
r2 = Rectangle(8, 6)
print("Rectangle 1 Area:", r1.area())
print("Rectangle 1 Perimeter:", r1.perimeter())
print("Rectangle 2 Area:", r2.area())
r1.compare(r2)


# In[21]:


for i in range(1, 6):
    for j in range(i):
        print(chr(65+j), end=" ")
    print()


# In[24]:


n=int(input("Enter a number"))
for i in range(1, n+1):
    for j in range(i, 0, -1):
        print(chr(64+j), end=" ")
    print()


# In[26]:


n = 4
for i in range(1, n+1):
    for j in range(i, 0, -1):
        print(chr(64+j), end=" ")
    print()


# In[1]:


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
biggest=lambda a,b,c:a if a>b and a>c else(b if b>c else c)
print("Biggest number is:", biggest(a, b, c))


# In[ ]:




