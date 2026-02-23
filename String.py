# Strings is a sequence of charachters enclosed within qoutes
language = "python"
print(language[3])
print("1+2")
print(1+2)
print(1 == 1)
print(1 == 2)

name1 = "Python"
name2 = 'Python'
print(name1 == name2)

print("hel\"p")
print("hel\np")
print("hel\tp")
print("hel\\l0")

# c:\user\vaid\document isko kaise likhe

directory = "c:\\user\\vaid\\document"
print(directory)


# string concatenation

a = "1"
b = "2"
print(a + b)

c = 1
d = 2
print(c + d)


first_Name = "Vishal"
last_Name = "Kumar"
full_Name = first_Name + " " + last_Name
print(full_Name)


age = 45
messgae = "My age is " + str(age)
print(messgae)


city = "Delhi" 
temp = 54
print("Temperature in " + city +" is "+  str(temp)+ " degrees Celsius.")


# f string
report = f"the temp in {city} is {temp} degrees Celsius"
print(report)


name = "Vishal"
print(f"My name is {name} is {name[0]}")



# PyPythonthon

print("Py"*2 + "thon"*2)

# length of string

a = "Python"
print(len(a))

print(len("Python is  a programming language"))
print(len("hello\nworld")) # \n is a new line character but it is also counted as a character in the string


print("apple" == "apple")
print("apple" == "Apple") # case sensitive



# string indexing and slicing

txt = "Python"
print(txt[len(txt)-1])
print(txt[-3])



txt = "Python is a programming language"
slice = txt[0:6]
print(slice)

print(txt[11:24])

#  pro

print(txt[12:15]) # default starting index is 0

# pto
print(txt[:6:2]) # default ending index is len(txt)


print(txt.upper())
print(txt.lower())

txt = "python is a programming language"
new_txt = txt.title()
print(new_txt)
print(txt.capitalize())

idx = txt.find("python")
print(idx)

txt = "       python is a programming language      k   "
print(txt.strip())
print(txt.lstrip())
print(txt.rstrip())

# String.find(substring, start, end)
text = "python is amazing , Python is fun"
idx = text.find("python")
print(text.find("is"))
print(idx)
print(text.find("fun"))
print(text.find("is",19)) # if substring is not found it returns -1

print(text.count("Python"))
print(text.count("is"))



# string index(substring , start, end)
print(text.find("java"))
# print(text.index("java"))

email ="vishalkumargmail.com"
print(email.find("@") == -1)

# string replace
txt = "Hello world"
print(txt.replace("world","python"))
# print(txt)


txt = "banana banana banana"
print(txt.replace("banana","apple",1)) # only first 2 occurences will be


text1="Python$"
text2="Python3"
print(text1.isalpha()) #true
print(text2.isalpha()) #false
print(text1.isalnum()) #true # ye aplha numeric hai
print(text2.isalnum()) #true

text1 = "23654"
text2 = "525Python"
print(text1.isdigit())
print(text2.isdigit())



# isspace

txt = "     \n"
print(txt.isspace()) # true

text ="12345"
print(text.isspace()) # false


# startswith endswith

text = "Python is a programming language"
print(text.startswith("Python")) #true
print(text.startswith("is")) #false
print(text.endswith("language")) #true
print(text.endswith("Python" )) #false
print(text.endswith("is" , 0, 9)) 


text_3 = "apple, banana , orange, grape"
print(text_3.split(","))

Sent = "python is a fun to learn"
print(Sent.split(" "))


# list ko string kaise kre
li = ["python", "is", "a", "programming", "language"]
print(" ".join(li)) # list ke elements ko space se join krke ek string bana


# .format method
name = "Vishal"
age = 34
message = "My name is {0} and mt age is {1}".format(name,age)
print(message)


# old style string formatting with % operator

name = "Vishal"
greeting = "Hello %s" % name
print(greeting)

# String is immutable

s = "hello"
print(id(s))

print(s[0])

# abb hello ki jgha mello krna
# s[0] = "M" ye work nhi krega
print("M" + s[1:])

s = "M" + s[1:]
print(s)
print(id(s)) # new string banegi to id change ho jayega


