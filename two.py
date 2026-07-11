mylist=[1,2,3,4,"salam",[5,6,7]]
print(mylist)
print(mylist[0])
print(mylist[4])
print(mylist[5][2])

mylist.append("bye")
print(mylist)
mydic={"key1":"value1","key2":"value2"}
print(mydic['key1'])

d={"name":"john","age":18,"grade":20}
print(d["age"])

d2={'10':{"name":"john","age":"18"},
    '20':{"name":"ali","age":"20"},
    '30':{"name":"reza","age":"22"}
    }
print(d2['10']["name"])

for i in d2:
    print(i)
    print(d2[i]["name"])
    print(d2[i]["age"])
    print("********************")

for k,v in d2.items():
    print(k,v)
myset={1,2,3}
myset.add(4)
print(myset)
list1 =[1,2,3,4,1,2]
print(list1)
print(set(lis))



