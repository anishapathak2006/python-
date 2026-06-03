# x=5
# y=7
# z=5
# print(id(x),id(y),id(z),)
# y=9
# print(id(x),id(y),id(z))

# name=input("enter your name")
# print(name)
# age=int(input("enter your age"))
# print(age)

# length=int(input("enter length of rectangle"))
# breadth=int(input("enter the breadth of rectangle"))
# area=length*breadth
# print("area of rectangle is: ",area)

# c1=int(input("enter the degree celcius value:"))
# F=c1*9/5+32
# print("the degree fahrenheit value is: ",F)


# radius=int(input("enter the radius of circle: "))
# area=3.14*radius**2
# circumference=2*3.14*radius
# print("the area of circle is: ",area)
# print("the circumference of circle is: ",circumference)

# age=int(input("enter the age of user: "))
# if age>=18:
#     print("user can vote")
# else:
#     print("user cant vote")

#     marks=int(input("enter the marks of student:"))
# if marks>=90:
#     print("grade is A")
# elif marks>=80:
#     print("grade is B")
# elif marks>=70:
#     print("grade is C")
# elif marks>=60:
#     print("grade is D")
# else:
#     print("grade is E")

#     number=int(input("enter a number:"))
# if number%3==0 and number%5==0:
#     print("divisible by both")
# else:
#     print("not divisible by both")

# side1=int(input("enter the side1 of triangle:"))
# side2=int(input("enter the side2 of triangle:"))
# side3=int(input("enter the side3 of triangle:"))
# if side1==side2 and side2==side3:
#     print("equilateral triangle")
# elif side1==side2 or side2==side3 or side1==side3:
#     print("isosceles triangle")
# else:
#     print("scalene triangle")

# year=int(input("enter the year:"))
# if year%100==0:
#     print("year is century ")

# else:
#     print("year is not  century") 

#     year=int(input("enter the year:"))
# if year%400==0 or year%4==0 and year%100!=0:
#     print("leap year")
# else:
#     print("not a ieap year")

#     unit=int(input("enter the electicity unit:"))
# if unit<=50:
#     bill=unit*0.50
# elif unit<=200:
#     bill=50*0.50+(unit-50)*0.75
# elif unit<=450:
#     bill=50*0.50+150*0.75+(unit-200)*1.20
# else:
#     bill=50*0.50+150*0.75+250*1.20+(unit-450)*1.50
# finalbill=bill+bill*0.2
# print("total eletricity bill will be :",finalbill)
   

# km=int(input("enter the distance in kilometers:"))
# if km<=10:
#     bill=km*11
# elif km<=100:
#     bill=10*11+(km-10)*10
# else:
#     bill=10*11+90*10+(km-100)*9
# print("the total bill", bill)

# for i in range(1,51,1):
#  if i%3==0 and i%5==0:
#    print("fizzbazz")
#  elif i%3==0:
#    print("fizz")
#  elif i%5==0:
#    print("bazz")
#  else:
#   print(i)


# for i in range(0,30,2):
#    print(i)

#    number=int(input("enter a number"))
# for i in range(1,number+1):
#     if number%i==0:
#         print(i)
    

# number=int(input("enter a number"))
# fact=1
# for i in range(1,number+1):
#  fact=fact*i
# print(fact)


# number=int(input("enter a no."))
# for i in range(2,number//2):
#     if number%i==0:
#         print("number is not prime")
#         break
# else:     
#     print("number is prime")

#     number= int(input("enter a  number"))
# i=2 
# while i<=number:
#     if number%i==0:
#         print(i)
#     i=i+1


# number= int(input("enter a  number"))
# count=0
# while number>0:
#       number=number//10
#       count+=1

# print("total count:",count)

# n=int(input("enter a number"))
# sum=0
# while n>0:
#     n=n//10
#     sum+=n
# print(sum)    

# list=[0,-4,-2,9,0,11,7,8,19,10]
# print(list[1::4])
# print(list[:-5:10])
# print(list[:-5:-10])

# list=[0,-4,-2,9,0,11,7,8,19,10]
# # list.append(-98)
# # list.insert(-4,78)
# list1=[2,44,5]
# list.extend(list1)
# print(list)

# list=[5,8,3,1,0,7]
# sum=0
# for i in list:
#     sum=sum+i #sum+=i
# print(sum)
# ans=[]
# for i in list:
#     ans.append(sum-i)
# print(ans)
# print(list)

# list=[[3,1,1,2],[50,9,8,10],[1,37,73]]
# ans=[]
# for i in range(len(list)):
#     temp=list[i].copy()
#     if i%2==0:
#         for j in range(len(temp)):
#             if temp[j]%2==0:
#                 temp[j]-=1
#         ans.append(temp)        
#     else:
#         for j in range(len(temp)):
#             if temp[j]%2!=0:
#                 temp[j]+=1
#         ans.append(temp) 
#     print(list)  
#     print(ans)         

# list=[3,4,0,0,6,2,0,6,7,6,0,0,0,9,10,7,4,4,5,3,0,0,2,9,7,1]
# non_zero=[]
# countzero=0
# for i in list:
#     if i==0:
#         countzero+=1
#     else:
#         non_zero.append(i)   
# result=non_zero+[0]*countzero
# print(result)

# list=[3,4,0,0,6,2,0,6,7,6,0,0,0,9,10,7,4,4,5,3,0,0,2,9,7,1]
# non_zero=[]
# countzero=0
# for i in list:
#     if i==0:
#         countzero+=1
#     else:
#         non_zero.append(i)   
# result=non_zero+[0]*countzero
# print(result)


# x="Hello everyone lets learn pyhton"
# x=x.split()
# rev=" "
# for i in x:
#     rev+=x[::-1]+" "
#  print(rev)    #1 method
 
# x="Hello everyone lets learn pyhton"
# y=x.split()
# rev=[]
# for i in y:
#     rev.append(i[::-1])
# result=" ".join(rev)
# print(result)

str="programming"
ch="m"
indices=[]
for i in str:
    if str[i]==ch:
        indices.append(i)
print(indices)

str ="this is test string for testing"
sub="test"
print(str.replace(sub," "))

str="programming"
unique=[]
for ch in str:
    if ch not in unique:
        unique.append(ch)
print(unique)

s="this is a test string for testing"
ch="t"
# words=s.split()
count =0
for  i in s:
    if i==ch:
        count+=1
print(count)        



s="this is a test string for testing"
ch="t"
words=s.split()
count=0
for i in words:
    if i.lower().startswith(ch.lower()):
        count += 1
print(count)    
 
s={1,2,3,4,"hello",3.4}
print(type(s))
print(s)

s={1,3,48,8}
# s.add((12,3,4))
# s.remove(37)  #show error when element not exist
# s.discard(37) # does not show error when element not exist
# s.clear()
# s.pop() #delete random element
print(s)


