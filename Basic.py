#print("hello world")


#name = "dev"
# print("name")
 
# print(name[1])
# print(name[2])

# address = "pilani" 
# print(len(address))

# temp ="45 days training"
# print(temp[0.5])
# address = "pilani"
# upper_case =address.upper()
# print("upper case :-",upper_case)

# add ="pilani" 
# lower_case=add.lower()
# print("lower case :-"lower_case)

# address = "pilani"
# print(address.capitalize())
# name ="dev"
# name.count() find
# name .index() find 
# name.find()

#intro = "I love jaava "
#intro.replace("java","python") 
#Ian ="python"
#print(lan.startswitch("py"))
#print(lan.endswith("an"))
#print(lan.endswith("on"))
 
 #num = "123"
 #char = "hello"
#  print(char.isdigit())-
#  print(char.isalpha())
#  print(char.isalpha())
#  print(char.isdecimal())
# print(char.isspace())
# print(char.isupper())
# print(char.irsdecimal())

# print(char*3)
# print(char+char)
# print(char/char)-no/in string 

#Char = "hello"
#rint(Char.strip())
#print(Char.rsplit())
#print(Char.rindex())

#---formaating

#name = "govind "
#print("my name is ",name)
#address ="jaipur"
#print("hello hii kaise ho aap , my name is {name}")






#indexing and slicing 
# print(lst[0])
# print(lst[2])
# print(lst[3])
# print(lst[-4])
# print(lst[-1])
# print(lst[5])
# print(lst[4])
# print(lst[-8])

# print(lst[0:8])


# lst = [1,2,3,4,5,6,7,8,"hello","hii",2.65]
# print(lst.append(100))
# print(lst)
# lst.insert(0,100)
# lst.insert(1,"pilani")
# print(lst)
# lst.extend([1,2,3,4,5,6,7,8,8])
# print(lst[4])
# print(lst[5])
# print(lst[1:6])
# print(lst[-1:0])

# lst =[1,2,3,4,5,"hello","hii","6.24"]
# lst.pop(0)
# #lst.remove()
# lst.clear()
# lst.copy()
# lst.index()
# lst.count()
# lst.sort()

# print(lst)
# lst1=[1,2,3,4,5]
# lst2=[1,2,3,4,5]
# print(lst1+lst2)
# print(lst1*lst2)
# print(lst1/lst2)
# print(lst1*2)


# a = 5
# b = 5.4
# c = 5+3j
# d = False
# print(a+b+c+d)

# a = 1
# b = 0 
# c = -1 
# if a and b :
#     print("hello")
#     if b and c:
#         print("5")
# else:
#      print("bye")




# student  =  {"name" : "praveen" , "age" : 19,
#             "branch" : "cs "}
# print(student)
# student["age"] = 40 # here we update the age from 19 to 40
# print(student)
# student["mobile_no"] = 8233401722 # here we add a new key value pair in the dictionary as aa mobile number
# print(student.keys())
# print(student.values())
# for key, value in student.items():
#     print(key, value)


# students = {
#     "student1": {"name": "praveen", "age": 19, "branch": "cs"},
#     "student2": {"name": "priya", "age": 20, "branch": "it"}
# }
    
# print(students["student1"]["branch"])


# lst = ["rahul", "praveen", "bhunu", "priya", "suman"]
# def greet (name):
#     print("Good morning", name)
# for i in range(5):
#     greet(lst[i])



# def square(x):
#     return x**2
# s= int(input("Enter a number: "))
# print(square(int(s)))


# use of lambda function 
# square = lambda x: x**2
# print(square(5))


#if we take value from user 
# square = lambda x: x**2
# s = int(input("Enter a number: "))
# print(square(s))

#...>>>>>>>>>>>>tupple<<<<<<<<<<<<<<......
#tupple is immutable ,heterogenous and ordered collection and contains different type of elements


# tpl = (1,2,3,4,5,6,111,555,"hello","hii")
# print("this is my tuple",tpl)
# print("len of my tuple",len(tpl))
# print("type of my tuple",type(tpl))   

# print(tpl.count("hello"))
# print(tpl.index("hello"))


#>>>>>>>>>>>>>>>>>>tupple collection<<<<<<<<<<<<<<<<<......
# a = 1,2,3,4,5,6,44,"hello","hii"
# print(a)
# print(type(a))
# print(len(a))
#if there is something like that then the is tuple like all values are stored 

#<<<<<<tupple unpacking<<<<<<<<<<<....
# a,b,c =(1,2,3)
# print(a)
# print(b)
# print(c)
# if there is three variable and three value then if  we print or stored the the two or one value than it cannot divide it that is why it is called tupple unpacking


# a ,b , c = (1,2,3)
# d ,e ,f = (4,5,6)
# print(a*b)
# print(b*c)
# print(a*c)
# print(a*d)

#<<<<<<<<<<<<tupple typecasting<<<<<<<<<<<<<<....
tpl =(1,2,3,4)
print("this is my tuple:",tpl)
print("type of my tuple:",type(tpl))
print("tupple convert into list:",)
lst = list(tpl)
print("list",lst)
print("type of my list",type(list))
lst.append(4)
print(list)

print("list convert into tuple>>>>>")
tpl = tuple(lst)
print(tpl)
print(type(tpl))

# >>>>>>>>dictionary<<<<<<<<<<<<<<<<<....
#dictionary = collection used to stored data 
#keys are unique and and immutable
student ={"name" : "rohit","class" : "2nd year"
        , "roll_numb" : 34 ,"branch": "cs b","address": "jasrapur","college" : "bkbiet"}
print("this is my dictionary:",student)
print(student['name'])
#if we want to print onne by one then we can print that value in student like this

print(student.get(('name')))



print(student.keys())
print(student.values())
# print(student.itmes())
print(student)
student['name'] = 'govind'

#task to do 
#update(arg)
# deepcopy(x)
# copy
# from
# student.setdefault()
# student.pop
# student.popitem()
#to pop branch 
# branch_remove = student.pop('branch')
# print("this is my dictionary:",student)
 

# question= make  a dictionary and take vaalue from user and print it

# student ={"name" : ["rohit","praveen"],"class" : "2nd year"
#          , "roll_numb" : 34 ,"branch": "cs b","address": "jasrapur","college" : "bkbiet"}
# print(student)





#<<<<<<<<<<<<<<<<<<<<<<set>>>>>>>>>>>>>>>>>>>>>>
# set are unordered 
# set are stored unique elements
# set are mutable
# set are unchangeble elements
# set = {}
  
# sat = {1,2,3,4,56,"hello","hi","nikhil"}
# print("this is my set:",sat)
# print("type of my set:",type(sat))
# print("len of my set:",len(sat))

# sat.add(501)
# print(sat)
# sat.remove("hello")
# print(sat) #if there is that value than it remove that otherwise it show us to error

# sut = {3,5,6,77,"byy"}

# print(sat & sut)#intersection here 

# sat.discard("hello")
# print(sat)

# print(sat | sut) #here we take union




# <<<<<<<<<<<<<<<<<<<<<<<<operator>>>>>>>>>>>>>>>>>>>.....
# arithmatic operator
# x=14
# y=3
# print(x+y)
# print(x-y)
# print(x*y)
# print(x/y)
# print(x%y)
# print(x**y)
# print(x//y)




# a = 10
# b = 3

# print("Arithmetic Operators")
# print("a + b =", a + b)
# print("a - b =", a - b)
# print("a * b =", a * b)
# print("a / b =", a / b)
# print("a // b =", a // b)
# print("a % b =", a % b)
# print("a * b =", a * b)

# """
# 2. ASSIGNMENT OPERATORS
#    =    Assign
#    +=   Add and Assign
#    -=   Subtract and Assign
#    *=   Multiply and Assign
#    /=   Divide and Assign
#    //=  Floor Divide and Assign
#    %=   Modulus and Assign
#    **=  Power and Assign
# """

# x = 10

# x += 5
# print("\nAssignment Operators")
# print("x += 5 :", x)

# x -= 3
# print("x -= 3 :", x)

# """
# 3. COMPARISON (RELATIONAL) OPERATORS
#    ==  Equal to
#    !=  Not Equal to
#    >   Greater than
#    <   Less than
#    >=  Greater than or Equal to
#    <=  Less than or Equal to
# """

# print("\nComparison Operators")
# print("a == b :", a == b)
# print("a != b :", a != b)
# print("a > b  :", a > b)
# print("a < b  :", a < b)
# print("a >= b :", a >= b)
# print("a <= b :", a <= b)

# """
# 4. LOGICAL OPERATORS
#    and  Returns True if both conditions are True
#    or   Returns True if at least one condition is True
#    not  Reverses the result
# """

# p = True
# q = False

# print("\nLogical Operators")
# print("p and q :", p and q)
# print("p or q  :", p or q)
# print("not p   :", not p)

# """
# 5. BITWISE OPERATORS
#    &   AND
#    |   OR
#    ^   XOR
#    ~   NOT
#    <<  Left Shift
#    >>  Right Shift
# """

# print("\nBitwise Operators")
# print("a & b  :", a & b)
# print("a | b  :", a | b)
# print("a ^ b  :", a ^ b)
# print("~a     :", ~a)
# print("a << 1 :", a << 1)
# print("a >> 1 :", a >> 1)

# """
# 6. MEMBERSHIP OPERATORS
#    in       Checks if value exists in sequence
#    not in   Checks if value does not exist in sequence
# """

# numbers = [1, 2, 3, 4, 5]

# print("\nMembership Operators")
# print("3 in numbers     :", 3 in numbers)
# print("10 in numbers    :", 10 in numbers)
# print("10 not in numbers:", 10 not in numbers)

# """
# 7. IDENTITY OPERATORS
#    is       Returns True if both variables refer to same object
#    is not   Returns True if variables refer to different objects
# """

# list1 = [1, 2, 3]
# list2 = list1
# list3 = [1, 2, 3]

# print("\nIdentity Operators")
# print("list1 is list2     :", list1 is list2)
# print("list1 is list3     :", list1 is list3)
# print("list1 is not list3 :", list1 is not list3)

