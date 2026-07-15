#   =====================Excercise - 1 =====================


# student = {"name":"Reza" , "Age":20 , "Major":"Computer" }
# print(student)
# print(student["name"])
# student["Age"] = 21
# print(student["Age"])
# student["City"] = "Tehran"
# print(student)

#   =====================Excercise - 2 =====================


# student = {
#     "name": "Ali",
#     "age": 19,
#     "major": "IT"
# }

# for keys in student.keys():
#     print(keys)


# for values in student.values():
#     print(values)

# for items in student.items():
#     print(items)



# for keys , values in student.items():
#     print(keys,":",values)

#   =====================Excercise - 3 =====================

# book = {
#     "title": "Python",
#     "author": "Ali",
#     "price": 500
# }

# print(book["title"])
# book["price"] = 600
# book["year"] = 2026
# book.pop("author")
# print(book)


#   =====================Excercise - 4 =====================


# user = {
#     "username": "reza",
#     "email": "test@gmail.com"
# }


# print(user["username"])

# print(user.get("phone","phone not found"))


#   =====================Excercise - 5 =====================

# products = {
#     "mouse": 500,
#     "keyboard": 900,
#     "monitor": 5000
# }


# for keys , values in products.items():
#     print(keys,"->",values)


#   =====================Excercise - 6 =====================
# dict_text_founder ={
    
# }

# text = "python is easy and python is powerful"

# text_splitter = []

# text_splitter = text.split(" ")

# for i in range(len(text_splitter)):
#     if text_splitter[i] not in dict_text_founder.keys():
#         dict_text_founder[text_splitter[i]] = 1
#     else:
#         dict_text_founder[text_splitter[i]] = dict_text_founder.get(text_splitter[i]) + 1

# print(dict_text_founder)

#   =====================Excercise - 7 =====================

# students = {
#     "Ali": {
#         "age": 20,
#         "score": 18
#     },

#     "Reza": {
#         "age": 21,
#         "score": 15
#     }
# }

# print(students["Ali"]["score"])

# students["Reza"]["age"] = 23

# students["Mina"] = {"age" : 19 , "score" : 20}



# print(students)

#   =====================Excercise - 8 =====================
# import math
# numbers = [1,2,3,4,5]

# ans_f = {}

# for i in range(len(numbers)):
#         ans_f[numbers[i]] = pow(numbers[i],2)

# print(ans_f)