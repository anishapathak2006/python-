# f=open("loop5.py","r")
# data=f.read()
# print(data)
# f.close()


# f=open("loop5.py","r")
# data=f.read(20)
# print(data)
# f.close()

# f=open("loop5.py","r")
# line1=f.readline()
# print(line1)
# line2=f.readline()
# print(line2)

# f.close()

# f=open("practice.text","w")
# f.write("hey guyyy good night")
# f.close()

# f=open("practice.text","a")
# f.write("hey guyyy good night")
# f.write("\n hello guyyy good night")
# f.close()

# f=open("samlpe","w")
# f.write("anisha pathak")
# f.close


# f=open("practice.text","r+")  
# # // rewrite from starting..
# f.write("ani")
# print(f.read())
# f.close()


# f=open("practice.text","w+")  
# # // truncate

# print(f.read())
# f.write("ani")
# f.close()


# f=open("practice.text","a+")  
# # // add at end

# print(f.read())
# f.write("\n subhu")
# f.close()

# with open("practice.text","r") as f:
#     data=f.read()
#     print(data)
# with open("practice.text","w") as f:
#     f.write("Hello, World!")


# import os
# os.remove("del")



##practice question
# with open("practice.txt","w") as f:
#     f.write("hi  everyone i am anisha.\n i am learning fileI/O.\nusing python .\n i like pyhton")

# with open("practice.txt","r") as f:
#        data=f.read()   
#        newdata=data.replace("python","c++")
#        print(newdata)
       
# with open("practice.txt","w") as f:
#        f.write(newdata)

# with open("practice.txt","r") as f:
#     data=f.read()
#     word="learning";
# if(data.find(word)!=-1):
#     print("FOUND")
# else:
#     print("NOT FOUND")

# def check_word():
#     word="learning";
#     with open("practice.txt","r") as f:
#       data=f.read()
    
#       if(data.find(word)!=-1):
#         print("FOUND")
#       else:
#         print("NOT FOUND")

# def check_line():
#     word="learning"
#     data=True
#     line_no=1
#     with open("practice.txt","r")as f:
#        while data:
#            data=f.readline()
#            if(word in data):
#                print(line_no)
#                return
#            line_no+=1
#     return -1
# print(check_line())



# with open ("number.text","r") as f:
#     data=f.read()
#     print(data)
#     num=""
#     for i in range(len(data)):
#         if data[i]==",":
#             n=(int(num))
            
            
#             if(n%2==0):
#                 print(n)
            
#             num=""  
#         else:
#                  num+=data[i]
        
#     if num!="":
#       n=int(num)
#       if(n%2==0):
#             print(m)


count=0;
with open ("number.text","r") as f:
    data=f.read()
    print(data)

list=data.split(",")
for i in list:
    if(int(i)%2==0):
        # print(i)
        count+=1
print(count)