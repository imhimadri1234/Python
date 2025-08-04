#loops
i=1
while i<=5:
    print("hello")
    i+=1
#print numbers from 1 to 5
j=1
while j<=5:
    print(j)
    j+=1
print("loop ended")
#print numbers from 1 to 100
k=1
while k<=100:
    print(k)
    k+=1
#print numbers from 100 to 1
l=100
while l>=1:
    print(l)
    l-=1
#print the multiplication table of a number n
n=int(input("enter number:"))
z=1
while z<=10:
    print(n*z)
    z+=1
#print the elements of the following list using a loop
nums=[1,4,9,16,25,36,49,64,81,100]
m=0
while m<len(nums):
    print(nums[m])
    m+=1
#search for a number x in this tuple using loop:
o=(1,4,9,16,25,36,49,64,81,100)
p=36
x=0
while x<len(o):
    if(o[x]==p):
        print("found at idx",x)
    x +=1


# Break & Continue
q=1
while q<=5:
    print(q)
    if(q==3):
        break
    q+=1
print("end of loop")

r=0
while r<=5:
    if(r==3):
        r+=1
        continue
    print(r)
    r+=1

#odd number print
s=1
while s<=10:
    if(s%2==0):
        s+=1
        continue
    print(s)
    s+=1
#even number print
t=1
while t<=10:
    if(t%2!=0):
        t+=1
        continue
    print(t)
    t+=1

#for loops
veggies=["potato","brinjal","ladyfinger","cucumber"]
for val in veggies:
    print(val)

#print the elements of the following list using for loop[1,4,9,16,25,36,49,64,81,100]
numbers=[1,4,9,16,25,6,49,64,81,100]

for el in numbers:
    print(el)

#search for a number x in this tuple using for loop[1,4,9,16,25,36,49,64,81,100]
numb=(1,4,9,16,25,36,49,64,81,100)
y=49
index=0
for ell in numb:
    if(ell ==y):
        print("number found at idx",index)
    index +=1

#range
seq=range(5)
for jj in seq:
    print(jj)
#pass statement
for bb in range(5):
    pass
print("some useful work")

#wap to find the sum of first n numbers(using while)
z=5
sum=0
for kk in range(1,z+1):
    sum+=1
print("total sum",sum)

#wap to find the factorial of first n numbers(using for)
w=5
fact=1
wx=1
while wx<=w:
    fact*=wx
    wx+=1
print("factorial=",fact)

