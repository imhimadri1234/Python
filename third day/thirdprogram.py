#list
marks=[94,87.5,95,2.5]
print(marks)
print(type(marks))
print(len(marks))
print(marks[0])
print(marks[1])
student=["karan",95.5,17,"kolkata"]
print(student[0])
student[0]="arun"
print(student)
#list slicing
marks1=[55,77,88,99,12]
print(marks1[1:4])
print(marks1[:5])

#list methods
list1=[2,1,3]
list1.append(4)
print(list1)
list1.sort()
print(list1)
list1.sort(reverse=True)
print(list1)
list1.reverse()
print(list1)
list2=[2,1,3]
list2.insert(1,5)
print(list2)
list2.remove(1)
print(list2)
#tuples
tup=(2,1,3,1)
print(tup[0])
print(tup[1])
print(type(tup))
print(tup.count(2))
print(tup.index(1))
#WAP to ask the user to enter names of their 3 favourite movies & store them in a list.
movies=[]
mov1=input("enter 1st movie:")
mov2=input("enter 2nd movie:")
mov3=input("enter 3rd movie:")
movies.append(mov1)
movies.append(mov2)
movies.append(mov3)
print(movies)
#WAP to check if a list contains a palindrome of elements.
list3=[1,2,1]
list4=[1,2,3]
copy_list3=list3.copy()
copy_list3.reverse()
if(copy_list3==list3):
    print("palindrome")
else:
    print("not palindrome")
