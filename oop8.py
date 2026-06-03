# class car:
#     wheel=4;
#     door=4;
#     window=6;
# maruti=car()
# print(car.wheel)

# kia=car()
# print(car.door)
# print(car.window)

# class Student:
#     std=int(input("enter your class"))
#     session=int(input("enter your session"))
# Studen1=Student()
# print(Student.std)
# Studen2=Student()
# print(Student.session)



# class Book:
#     print("story book")

# Book1=Book() 

# class Rectangle:
#     length=int(input("enter length"))
#     width=int(input("enter width"))
#     area=length*width;
#     print(area)
# calulate=Rectangle()

# class Student:
#    name="anisha"
#    def __inti__():
#       print("add new student ")
      
#       S1=Student()
      
# class Student:
#    name="anisha"
#    def __inti__(self): 
#       # self basic s1
#       print(self)
#       print("add new student ")
      
#       S1=Student()
#       print(S1)

# class Student:
#     def __init__(self , fullname):
#       self.name = fullname
#       print("new student addesd")

# s1=Student("kridha")
# print(s1.name)


# class Student:
#     def __init__(self , name,marks):
#       self.name = name
#       self.marks=marks
#       print("new student addesd")

#     def __init__(self ):
#       #defaul constructer
#       pass
     
 
# s1=Student("kridha",93)
# print(s1.name,s1.marks)


# s2=Student("kashvi",92)
# print(s2.name,s2.marks)
# #phir para ke accord chl jata h


# class Student:
#     college_name="global"
    
#     def __init__(self , fullname):
#       self.name = fullname
#       print("new student addesd")

# s1=Student("kridha")
# print(s1.name)
# print(s1.college_name)
# s2=Student("kridha")
# print(s2.name)
# print(s2.college_name)


# class Student:
#     college_name="global"
#     name="alexa"
#     def __init__(self , fullname):
#       self.name = fullname
#       print("new student addesd")
# #alway obj attri priority
# s1=Student("kamya")
# print(s1.name)
# print(s1.college_name)



# //Methd
# class Student:
#     def __init__(self ,fullname,marks):
#        self.name=fullname
#        self.marks=marks;
#     def hello(self):
#        print("welcone",self.name)

#     def getmarks(self):
#        return self.marks
# s1=Student("Anisha Pathak",99)
# s1.hello()
# print(s1.getmarks())

# class Student:
#     def __init__(self,fullname,marks):
#         self.name=fullname;
#         self.marks=marks;
#     def avg(self):
#         sum=0;
#         for val  in self.marks:
#             sum+=val;
            
#         print("hiii ",self.name,"your marks avg marks is",sum/3)
# s1=Student("Anaira",[98,97,93])
# s1.avg()
# s2=Student("abhagya",[99,85,92])
# s2.avg()
    
# s3=Student("avanya",[95,94,90])
# s3.avg()
# s1.name="amany"
# s1.avg()


# abstraction

# class Car:
#  def __init__(self,brand):
#      self.carbrand=brand
#      print(self.carbrand)
#  @staticmethod
#  def start():
#     print("yeeyy car is start")
# Car1=Car("nexa")
# Car1.start()


# //abstraction
# class Car:
#     def __init__(self):
#         self.clutch=False;
#         self.acc=False;
#         self.brk=True;
#     def start(self):
#         self.clutch=True;
#         self.acc=True;
#         self.brk=False;
#         print("car is starttt")
# c1=Car()
# c1.start()

# //encapsulation



# class Bankaccount():
#     def __init__(self,bal,accno):
#         self.balance=bal;
#         self.account_number=accno;
        
#     def credit(self,amount):
#         self.balance+=amount;
#         print("Rs.",amount,"was credit")
#         print("total balance=",self.total_balance())
#     def debit(self,amount):
#         self.balance-=amount;
#         print("Rs.",amount,"was debit")
#         print("total balance=",self.total_balance())
#     def total_balance(self):
#         return self.total_balance;
# acc1=Bankaccount(10000,241051)
# acc1.debit(1500)

# acc1.credit(25000)

# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks
    
# s1=Student("Aniaha",[98,96,91])
# print(s1.name)
# del s1
# print(s1.marks)
# print(s1.name)

#// private



# class Account: 
#     def __init__(self,num,passw):
#        self.account_number = num
#        self.__account_password  = passw
    
# acc1=Account("123474","abc32211")
#     print(acc1.account_password)  
# # error __ private cant access outside the class,,


# class Account: 
#     def __init__(self,num,passw):
#        self.account_number = num
#        self.__account_password  = passw
#     def getpassword(self):
#          print("your password is",self.__account_password)            
       
# acc1=Account("123474","abc32211")
# print(acc1.account_number)
# print(acc1.getpassword()) 


# class Proper:
#     __wish="good maornig"
#     def __getwish(self):
# #         print("greeting is" ,self.__wish)
#   // private method cant access outside the class
# p1=Proper()
# print(p1._getwish())

# class Proper:
#     __wish="good morning"
#     def __getwish(self,wish):
#         print("welcomeee",self.__wish )
        
# #   // private method can access inside the class

#     def setwish(self):
#         self.__getwish(self.__wish)
# p1=Proper()
# print(p1.setwish())

# //inheritance
# class Car:
#     car_manufacture="india"
#     @staticmethod
#     def  start():
#         print("car is started")
#     @staticmethod
#     def stop():
#         print("car is stopped")

# class toyota(Car):
#             def __init__(self,model):
#                 self.model=model
#                 print("toyota",self.model,"is manufactured in",self.car_manufacture)


# c1=toyota("camry")
# print(c1.car_manufacture)
# c2=toyota("corolla")
# print(c2.start())
# print(c2.model)

# class Car:
#     car_manufacture="india"
#     @staticmethod
#     def  start():
#         print("car is started")
#     @staticmethod
#     def stop():
#         print("car is stopped")

# class toyota(Car):
#             def __init__(self,brand):
#                 self.brand=brand
#                 print("toyota",self.brand,"is manufactured in",self.car_manufacture)
# class Nexa(toyota):
#             def __init__(self,type):
#                     self.type=type
#                     print("nexa",self.type,"is a type of toyota")
# c1=Nexa("petrol")
# print(c1.stop())                 
# class Terrestrial:
#         def __init__(self,name1):
#                 self.name1=name1
#                 print("lived in land")
# class Aquatic:
#         def __init__(self,name2):
#                 self.name2=name2
#                 print("lived in water")
# class Amphibious(Terrestrial, Aquatic):
#         def __init__(self,name):
#                 self.name=name
#                 print("lived in water and land")
# a1=Amphibious("frog")
# a1=Aquatic("fish")


# class Car:
#     def __init__(self,type):
#      self.type=type;
#     @staticmethod
#     def start():
#        print("CAR IS START")
#     @staticmethod
#     def stop():
#        print("CAR IS STOP")
# class Nexa(Car): 
#     def __init__(self ,name,type):
#         self.name=name;
#         # #parent class  methd access
#         super().__init__(type)
#         super().start()
# c1=Nexa("xl6","petrol")
# print(c1.type)

# // class method
# class Person :
#     name="any"
#     def change(self,name):
#         self.name=name
# p1=Person()
# p1.change("tommy")
# print(p1.name)
# print(Person.name)
# #obj chanfe nhi kr new crete kr rha h
# class Person :
#     name="any"
#     def change(self,name):
#         Person.name=name
#         # //obj cmpl chng
# p1=Person()
# p1.change("tommy")
# print(p1.name)
# print(Person.name)

# class Person :
#     name="any"
#     def change(self,name):
#        self.__class__.name="tommy"
# p1=Person()
# p1.change("tommy")
# print(p1.name)
# print(Person.name)
# #clss same
# class Person :
#     name="any"
#     @classmethod
#     def change(cls,name):
#         cls.name=name
# p1=Person()
# p1.change("tommy")
# print(p1.name)
# print(Person.name)
   
# # problemclass Student:
#     def __init__(self,p,c,m):
#         self.physics=p;
#         self.chemistry=c;
#         self.maths=m;
# 

# class Student:
#     def __init__(self,p,c,m):
#         self.physics=p;
#         self.chemistry=c;
#         self.maths=m;
#         self.percentage=(self.physics+self.chemistry+self.maths)*100/3
        
# st1=Student(95,98,100)
# print(st1.percentage)

# st1.physics=90;
# print(st1.physics)
# print(st1.percentage)
# percent me change nhi aya

# //solve1(normal)
# class Student:
#     def __init__(self,p,c,m):
#         self.physics=p;
#         self.chemistry=c;
#         self.maths=m;
        
#     def calper(self):
#         self.percentage= str((self.physics+self.chemistry+self.maths)*100/3)+"%";
        
# st1=Student(95,98,100)
# st1.calper()
# print(st1.percentage)

# st1.physics=90;

# st1.calper()
# print(st1.percentage)


# #  //solu2(property)

# class Student:
#     def __init__(self,p,c,m):
#         self.physics=p
#         self.chemistry=c
#         self.maths=m
#     @property
#     def calper(self):
#           return str((self.physics+self.chemistry+self.maths)*100/300)+"%"
        

# s1=Student(95,98,100)
# print(s1.calper)
# s1.physics=90
# print(s1.calper)


# //polymorphisms

# print(9+9);   #add
# print(type(9))
# print("hello"+"guyyss");    #concatenation
# print(type("hello"))
# print([1,2,3]+[4,5,6])    #merge
# print(type([1,2,3]))

# //complex number

# class Complex:
#     def __init__(self,rl,img):
#        self.real=rl;
#        self.imaginary=img;
#     def showno(self):
#         print(self.real,"i+",self.imaginary,"j")
#     def __add__(self,obj):
#         newreal=num1.real+num2.real;
#         newimaginary=num1.imaginary+num2.imaginary;
#         return  Complex(newreal,newimaginary)


# num1=Complex(3,8)
# num1.showno()

# num2=Complex(2,3)
# num2.showno()

# result=num1+num2
# result.showno()


# class Complex:
#     def __init__(self,rl,img):
#        self.real=rl;
#        self.imaginary=img;
#     def showno(self):
#         print(self.real,"i+",self.imaginary,"j")
#     def __sub__(self,obj):
#         newreal=num1.real-num2.real;
#         newimaginary=num1.imaginary-num2.imaginary;
#         return  Complex(newreal,newimaginary)


# num1=Complex(3,8)
# num1.showno()

# num2=Complex(2,3)
# num2.showno()

# result=num1-num2
# result.showno()

# class Complex:
#     def __init__(self,rl,img):
#         self.real=rl
#         self.imaginary=img
#     def showno(self):
#         print(self.real,"i+",self.imaginary,"j")
#     def __mul__(self,obj):
#        newreal = self.real*obj.real;
#        newimaginary = self.imaginary*obj.imaginary;
#        return Complex(newreal,newimaginary)
# num1 = Complex(2,4)
# num1.showno()

# num2 = Complex(3,6)
# num2.showno()
# result=num1 * num2;
# result.showno()

# class Circle:
#     def __init__(self ,rd):
#         self.radius=rd
   
#     def area(self):
#         return 3.14*self.radius*self.radius
#     def perimeter(self):
#         return 2*3.14*self.radius
# c1=Circle(5)
# print(c1.area())
# print(c1.perimeter())

# class Employ:
#     def __init__(self,rl,dpm,slr):
#         self.role=rl;
#         self.department=dpm;
#         self.salary=slr;
#     def showdetail(self):
#         print("role =",self.role)
#         print("department=",self.department)
#         print("salary =",self.salary)

# e1=Employ("accuntance" ,"financial",75000)
# e1.showdetail()


# class Employ:
#     def __init__(self,rl,dpm,slr):
#         self.role=rl;
#         self.department=dpm;
#         self.salary=slr;
#     def showdetail(self):
#         print("role =",self.role)
#         print("department=",self.department)
#         print("salary =",self.salary)
#         print("name =",self.name)
#         print("age =",self.age)

# class Engineer(Employ):
#     def __init__(self,name,age):
#         self.name=name;
#         self.age=age;
#         super().__init__("accuntance" ,"financial",75000)
# eng1=Engineer("liana",34)
# eng1.showdetail()


# class Order:
#     def __init__(self,item,prize):
#         self.item=item;
#         self.prize=prize;
#     def __gt__(self, obj):
#        return self.prize>obj.prize;  
# ord1=Order("chips",50)
# ord2=Order("icecream",100)
# print(ord1>ord2)