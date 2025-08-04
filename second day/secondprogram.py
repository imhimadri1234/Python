#strings
str1="This is a string.\n we are creating it in python."
print(str1)
str2="This is a string.\t we are creating it in python."
print(str2)
#concatenation string
str3="himadri"
str4="das"
print(str3+str4)
#length string
str5="apna"
len5=len(str5)
print(len5)
#indexing
str6="himadri_das"
ch=str6[0]
print(ch)
#slicing
str7="himadri das"
print(str7[0:3])
print(str7[-3:-1])
#string functions
str8="i am from studying python from book"
print(str8.endswith("ook"))
print(str8.capitalize())
print(str8.replace("t","o"))
print(str8.find("o"))
print(str8.count("from"))

#WAP to input user's first name & print its length
name=input("enter your name:")
print("length of your name is",len(name))
#WAP to find the occurrence of '$' in a string
str9="hi,$iam the $ symbol $85"
print(str9.count("$"))
#conditional statement
light="purple"
if(light=="red"):
    print("stop")
elif(light=="green"):
    print("go")
elif(light=="yellow"):
    print("look")
else:
    print("light is broken")    

#grade students based on marks
marks=int(input("enter student marks:"))
if(marks >= 90):
    grade="A"
elif(marks >= 80 and marks < 90):
    grade="B"
elif(marks >= 70 and marks < 80):
    grade="C"
else:
    grade="D"

print("grade of the student",grade)
#nesting
age=34
if(age>=18):
    if(age>=80):
        print("cannot drive")
    else:
        print("can drive")
else:
    print("cannot drive")

#WAP to check if a number entered by the user is odd or even
num=int(input("enter number:"))
if(num%2==0):
    print("even")
else:
    print("odd")

#WAP to find the greatest of 3 number entered by the user
a=int(input("enter first number:"))
b=int(input("enter second number:"))
c=int(input("enter third number:"))
if(a>b and a>=c):
    print("first number is largest",a)
elif(b>=c):
    print("second number is largest",b)
else:
    print("third is largest",c)

#WAP to check if a number is a multiple of 7 or not
x=int(input("enter number:"))
if(x%7==0):
    print("multiple of 7")
else:
    print("not a multiple")
