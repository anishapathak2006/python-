# dict={
#     "name": "anisha",
#     "age": "19",
#     "marks":[85,98,79],
#     "address":"jabalpur",
#     "topic": ( "dictionary", "set" ),
# }
# print(type(dict))
# print(dict["topic"])
# dict["marks"].append(95)
# # dict["name"] = "ANISHA" overwriting
# dict["surname"]="PATHAK"
# # print(dict["gender"])error because "gender" key does not exist
# print(dict)


from hashlib import new
from turtle import update
from unicodedata import name


# null_dict={

# }
# null_dict["name"] = "ashi"
# print(null_dict)


# student={
#     "name":"john",
#     "roll_no":1023,
#     "subject":{
#         "physics": 85,
#         "math": 90,
#         "chemistry": 78
#     },
#     "percent": 84.33
#  }
# print(student["subject"]["math"])
# print(student.keys())
# print(list(student.keys()))
# # length
# print(len(student))
# print(student.values())
# print(list(student.values()))
# # return pair
# print(student.items())
# print(list(student.items()))
# pair = list(student.items())
# print(pair[3])
# key se value return
# # print(student.get("percentage"))
# student.update({"city":"mumbai"})
# # print(student)
# new_student={"city":"mumbai","age":20,"name":"sita"}   # update previous value of name
# student.update(new_student)
# print(student)

# set

# collection={1,2,2,"hello",1.22,5} # unordered
# print(collection)
# print(type(collection))
# print(len(collection))

# set1={}
# print(type(set1))   # because it is the syntax of dictionary
# set2=set()
# print(type(set2)) # this is syntax of empty set
# set2.add(1)
# set2.add(2)
# set2.add(1)
# set2.add(3)
# set2.add(("apna","college"))# tuple is immutable

# set2.remove((1))
# set2.clear()
# print(len(set2))


# set1={1,2,3,4,5}
# set2={4,5,6,7,8}
# set=set1.union(set2) # combine and repeatation not allow
# sets=set1.intersection(set2) # return common value only
# print(sets)

# # practice question
# dict={
#     "table":["a piece of furniture","a list of fact and figure"],
#     "cat":"a small animal"
# }
# print(dict)
# subjects={"java","javascript","python","c++","c","python","java","c++","python","java"}
# print(len(subjects))

#by self
# null_dict={
# }
# null_dict["maths"]=89
# null_dict["physics"]=90
# null_dict["chemistry"]=96
# print(null_dict)

# marks={

# }
# x=int(input("enter marks of phy:"))
# marks.update({"physics":x})
# y=int(input("enter marks of chem:"))
# marks.update({"chemistry":y})
# z=int(input("eneter marks of maths:"))
# marks.update({"maths":z})
# print(marks)
# 1
# value={9,9.0} # set can contain both int and float but python will consider them as same
# print(value)
# 2
# value={9,"9.0"} # as a string
# print(value)
#3
value={
    ("int",9),
    ("float",9.0)
}
print(value)