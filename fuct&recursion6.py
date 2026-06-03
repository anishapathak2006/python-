# def calsum(a, b): # function define
#     sum=a+b
#     print(sum)
#     

# calsum(67,9) # function call

# calsum(24, 800)
#function defination
# def cal_sum(a,b):  # a,b parametre
#     return a+b
#       #function call
# sum=cal_sum(2,3) # 2,3, argument 
# print(sum)


# def hp():
#     print("hello baccho")
# hp()
#    # does not have any return value
# output=hp()
# print(output)

# def cal_average(a, b, c):
#     average=(a+b+c)/3
#     print(average)
#     return average

# avr=cal_average(8, 7, 8)
# print(avr)
# cal_average(5, 5, 5)

# def cal_product(a=5,b=9):
    
#     print(a*b)
#     return a*b

# cal_product()


# def cal_product(a,b=9): #non defult argument follow default argument
    
#     print(a*b)
#     return a*b

# cal_product(4)

#practice question
# cities=["jabalpur","bhopal","gwaliar","indore"]
# games=["cricket","hockey","badmiton","bollyball","baseball"]
# def print_len(list):
#     print(len(list))
# print_len(cities)
# print_len(game)


# def print_list(list):
#     for el in list:
#         print(el,end=" ")
# print_list(games)               
# my logic
# def print_fact(n):
#     fact=1
#     i=1
#     while i<=n:
#         fact=fact*i  
#         print(fact)
#         i+=1  
# print_fact(3)
# def print_fact(n):
#     fact=1
#     for i in range(1,n+1):

#         fact*=i  
#     print(fact)
         
# print_fact(3)

# def converter(usd_val):
#     inr_val=usd_val*83
#     print(usd_val,"USD=",inr_val,"INR")
# converter(2)
       

# def print_eo(n):
#     if n%2==0:
#         print("even")
#     else:
#         print("odd")
# print_eo(56)       
#parctice question

# def square(num):
#     # print(num**2)
#     return(num**2)
# # square(7)
# result=square(7)  # does not print if value does not return
# print(result)

# def sum(n,m):
#     return(n+m)
# print(sum(33,57))    

# def multiply(p1,p2):
#     return(p1*p2)
# print(multiply(5,'a'))
# import math
# def circle(r):
#     area=math.pi*r**2 # also use 3.14
#     circumference=2*math.pi*r
#     return(area,circumference)
# print(circle(3))
# print(circle(5))

# def greet(name="anisha"): # anisha is default value
#     return("hell0," + name + "!")
# print(greet("shubh"))
# print(greet()) # if value not give when use default value
#1
# def cube(n):
#     print(n**3)
#     return(n**3)
# # cube(3) 
# cube= lambda x:x**3 # lambda only used single tine & can't store in another variable
# print(cube(7))

# # #multiple parameter
# def sum_all(*args):
#     print(args)
#     return(sum(args))# agar return nhi krte tho function call me none ata
     
# print(sum_all(1,3,5,2,9,4))
# print(sum_all(23,45,65,98,8))


# def sum_all(*args): # any name 
#     print(args)
#     for i in args:
#         print(i*2,end=" ")
#     return(sum(args))# agar return nhi krte tho function call me none ata
     
# print(sum_all(1,3,5,2,9,4))
# # print(sum_all(23,45,65,98,8))

# def kwargs(hero,movie):
#     print("hero", "=", hero,"movie","=",movie)

# # print(kwargs(hero="ranvir",movie="dhurandhar")) #case 1  
# # print(kwargs(movie="dhurandhar",hero="ranvir")) # case2=order change accept
# print(kwargs(hero="ranvir",movie="dhurandhar",heroin="xyz")) #error
# #solution of error

# def kwargs(**kwargs):
#     for key,value in kwargs.items():
#         print(f"{key}:{value}")
# print(kwargs(hero="ranvir",movie="dhurandhar",heroin="xyz"))

# def even_generate(limit):
    
#     for i in range(2,limit+1,2):
#         yield i
# print(even_generate(10))
# for num in even_generate(10):
#     print(num)


# #  positional args: sequence matter()
# def fun(name,age,address):
#     print("name:",name)
#     print("age:",age)
#     print("local address:", address)
# fun("anisha",19,"shahpura")    
    
# args(*):mutliple paramter
# def fun(*args):
#     print(args)
#     return(args)
# # (fun("jabalpur is the most beautiful city"))
# def fun(*args):
#     for i in args:
#         if i%2==0:
#             print("even",end="  ")
#         else:
#             print("odd",end=" ")  
#     return("even")   
#     return("odd")  
# ((fun(1,2,3,4,5,6,7,8,9,20)))
#keyword : unorder
# def funct(name,age,address):
#     print("name:",name)
#     print("age:",age)
#     print("local address:", address)
# x=funct(age=19,address="jbp",name="anisha")
# print(x)

# # multiple keyword args
# def function(**kwargs):
#  print(type(kwargs))
#  return(kwargs)
#  print(type(kwargs))
# print(function(a=1,b="hii",c="hello",d=67.3))
# local variable
# def funct():
#     n=24
#     print(n)
# funct()
# print(x) error generate
#global variable
# x=89
# def funct():
#     x=89
#     print(x)
# funct()
# print(x) #print two time because global variable declare outside the function
# x=10
# def funct():
#     x=100
#     print(x) # local vari
# funct()# 100
# print(x) # global vari (10)
# x=10
# def funct():
#     x=x+15 # error becuse it global vari(global cant modified)
#     print(x) 
# funct()
# print(x)
# #  remove erro
# x=10
# def funct():
#     global x #difined
#     x=x=15
#     print(x) 
# funct()
# print(x)


# def show(n):
#     if n==0:
#         return
#     print(n)
#     show(n-1)
#     print("end")
# show(5)


# def fact(n):
#     if (n==0 or n==1):
#         return 1;
#     else:
#         return n*fact(n-1)
# print(fact(3))

# def sum(n):
#     if (n==0):
#         return 0
#     else:
#         return sum(n-1)+n
    
# print(sum(3))

# def listprint(list,index):
#     if index == len(list):
#         return;
#     else:
#         print(list[index])
#         listprint(list,index+1)
# print(listprint([1,2,3


# def sumdigit(dig):
#     if(dig==0):
#         return 0;
#     else:
#         last_digit=dig%10
#         return sumdigit(dig//10)+last_digit
# print(sumdigit(12345))


# def countdigit(digit):
#     if (digit==0):
#         return 0
#     else:
#         return 1+countdigit(digit//10)
# print(countdigit(2345))

# def converter(decimal):
#     if (decimal==0):
#         return;
#     else:
#         converter(decimal//2)
#         print(decimal%2,end=" ")
# converter(108)

# def hcf(a,b):
#     if b==0:
#         return a;
#     else:
#         return hcf(b,a%b)
# print(hcf(20,30))