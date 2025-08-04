#Function
def calc_sum(a, b):
    sum=a+b
    print(sum)
    return sum
calc_sum(5, 10)
calc_sum(2, 10)
calc_sum(12, 17)
#average of 3 numbers
def calc_avg(a,b,c):
    sum=a+b+c
    avg=sum/3
    print(avg)
    return avg
calc_avg(98, 97, 95)
#default parameters
def cal_prod(a=1,b=1):
    print(a*b)
    return a*b
cal_prod()
#WAP to print the length of a list.(list is the parameter)
cities=["delhi","gurgaon","noida","mumbai"]
heroes=["thor","ironman","captain america","chota bheem"]
def print_len(list):
    print(len(list))
print_len(cities)
print_len(heroes)

# WAP to print the elements of a list in asingle line.(list is the parameter)
heroes=["thor","ironman","captain america","chota bheem"]
def print_len(list):
    print(len(list))
def print_list(list):
    for item in list:
        print(item,end=" ")
print_list(heroes)
print()

# WAP to find the factorial of n(n is the parameter)
n=5
def calc_fact(n):
    fact=1
    for i in range(1,n+1):
        fact *=i
    print(fact)
calc_fact(6)

# WAP to convert USD to INR
def converter(usd_val):
    inr_val=usd_val*83
    print(usd_val,"USD=",inr_val,"INR")
converter(1)

##recursion
# print n to 1 backwards
def show(b):
    if(b==0):
        return
    print(b)
    show(b-1)
show(5)
#returns m!
def fact(m):
    if(m==0 or m==1):
        return 1
    return fact(m-1)*m
print(fact(5))
# Write a recursive function to calculate the sum of first n natural numbers
def calcu_sum(o):
    if(o==0):
        return 0
    return calcu_sum(o-1)+o
sum=calcu_sum(5)
print(sum)
# Write a recursive function to print all elements in a list
fruits=["mango","lichi","orange","banana","pineapple","apple"]
def print_list(list,idx=0):
    if(idx==len(list)):
        return
    print(list[idx])
    print_list(list,idx+1)
print_list(fruits)
