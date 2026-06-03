# i=1
# while i<=110:
#     print("hello world",i)
#     i += 1
# i=1

# i=5
# while i>=1:
#     print("hii")
#     i-=1

# print("end of loop")
#pratice question

# i=1
# while i<=100:
#     print(i)
#     i+=1

# i=100
# while i>=1:
#     print(i)
#     i-=1

# i=1
# while i<=10:
#     ni=3*i
#     print(ni)
#     i+=1

# list=[1,4,9,16,25,36,49,64,81,100]
# index=0
# while index<len(list):
#     print(list[index])
#     index+=1

# tuple=(1,4,9,16,25,36,49,64,81,100,25)
# index=0
# x=25
# while index<len(tuple):
#     if tuple[index]==x:
#         print("found at index ",index)
        
#     else:
#         print("finding")
#     index+=1
# print("end of loop") 
# 
  
# # break and continue
# i=1
# while i<=5:
#     if i==3:
    #     break # after this loop will terminate
#     print(i)
#     i+=1
# print("end of loop")'


# i=1
# while i<=5:
#     if i==3:
#         continue # after this loop will skip the current iteration only

#     print(i)
#     i+=1
# print("end of loop")
#i=1
# while i<=10:
#     if i%2==0:
#         i+=1
#         continue
#     else:
#         print(i)
#         i+=1

# i=1
# while i<=10:
#     if i%2!=0:
#          i+=1
#          continue
    
#     print(i)
#     i+=1

# for loop
# vaggies=["carrot","potato","tomato","brijal"]
# for veg in vaggies:
#     print(veg)

# tuple=(1,2,3,4,5,)
# for value in tuple:
#     print(value)

# str="apnacollege"
# for ch in str:
# #     print(ch)
# # else:  # optional
# #     print("END@")
#   if ch=="q":
#     break
#   print(ch)
# else:
#     print("end")
  

  
  #practise question


# list=[1,4,9,16,25,36,49,64,81,100]
# for val in list:
#     print(val)
# else:
#     print("end of list")

# tuple=(1,4,9,16,25,36,81,49,64,81,100)
# x=81
# for value in tuple:
#     if tuple[value]==x:
#         print("value is found at", value)
#         break
# else:
#     print("value is not found")
# tuple=(1,4,9,16,25,36,81,49,64,81,100,49)
# x=49


# idx=0
# for el in tuple:
#     if el==x:
#         print("el is found at idx",idx) ## tse break if only want to find first ocurance
#     idx=idx+1

# # print(range(5))# no does nor print

# seq=range(5) # in give value
# print(seq[2])
        
# seq=range(5)
# for i in seq:
#     print(i)


# for i in range(11): #(start)
#      print(i)

# for i in range (1,11): #(start,end)
#     print(i)

# for i in range (0,11,3):#(start,end,step)
#     if i%2==0:
#         print(i)
# for i in range(2,21,2):
#     print(i)

#practice question

# for i in range(1,101,1):
#     print(i)

# for i in range(101,0,-1):
#     print(i)

# n=int(input("eneter a number"))
# for i in range(1,11,1):
#     table=n*i
#     print(table)

# for i in range(5):
#     pass # it is used so program does not give error   

# if i>5:
#     pass
# print(" for same imp working as a placeholder")

# n=5
# sum=0
# i=1
# while i<=n:
#     sum+=i
#     i+=1
# print("total sum:", sum)
 
# n=3
# fact=1
# for i in range(1,n+1,1):
#     fact*=i
    
# print("factorial is",fact)



# list= [1,2,3,4,5,6,7,8,9,10]
# counteven=0
# countodd=0
# for i in list:
#     if i%2==0:
#         counteven+=1
        
#     else:
#        countodd+=1
# print("count of even numbers:", counteven)
# print("count of odd numbers:", countodd)

# num=int(input("enter a number:"))
# i=2
# while i<num:
#     if num%i==0:
#         print("not prime num")
        
#         break
#     i+=1
# else:
#    print("prime num")

# num=12345
# rev=0
# while num>0:
#    digit=num%10
#    rev=rev*10+digit
#    num=num//10
# print("reversed number:", rev)



# num=1212
# temp=num
# rev=0
# while num>0:
#   digit=num%10
#   rev=rev*10+digit
#   num//=10
# if temp==rev:
#     print("palindrome")
# else:
#     print("not palindrome")
  
# num=153
# temp=num
# sum=0 
# # count digit
# digicount=len(str(num))
# while num>0:
#     digit=num%10
#     sum=digit**digicount+sum
#     num=num//10
# if temp==sum:
#     print("armstrong no")
# else:
#     print("not armstrong no")

# num = [23,45,46,64,23,455]
# large=num[0]
# for i in num:
#     if i>large:
#         large=i
#         print("largest number:" ,large)

# str="hello everyome"
# count=0
# for ch in str:
#     if ch in "aeiou":
#         print(ch)
#         count+=1
# print("total vowels:",count)
# n=5
# for i in range(1,n+1):
#     for j in range(1,i):
#         print(end="*")
#     print ("*")


# for i in range(1,26):
#     if i%3==0 and i%5==0:
#         print(i)

# num=379
# count =0
# while num>0:
#     count+=1
#     num=num//10
# print("digit",count)
    
num=int(input("enter a number"))
a,b=0,1
for i in range(num):
    print(a,end=" ")
    a,b=b,a+b