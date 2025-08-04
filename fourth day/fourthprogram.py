#Dictionary 
info={
    "key":"value",
    "name":"himadri",
    "topics":("dict","set"),
    "learning":"coding",
    "age":20,
    "marks":98.7,
    "is_adult":True
}
info["name"]="riju"
info["surname"]="das"
print(info)
#null dictionary
null_dict={}
print(null_dict)

student={
    "name":"rahul kumar",
    "subjects":{
        "phy":97,
        "chem":85,
        "math":94
    }
}
print(student)
#nested dictionary
print(student["subjects"]["math"])
#dictionary methods
print(student.keys())
print(len(student))
print(list(student.keys()))
print(student.values())
print(student.items())
print(student.get("name"))
student.update({"city":"delhi"})
print(student)
#set
collection={1,2,3,4}
print(collection)
print(type(collection))
#set methods
collection1=set()
collection1.add(1)
collection1.add(2)
collection1.add(2)
collection1.remove(1)
collection1.add(3)
collection1.clear()
print(collection1)
set1={1,2,30}
set2={4,2,40}
print(set1.union(set2))
print(set1.intersection(set2))

