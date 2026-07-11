a = 10
b = 'a'
s = "iran"
print (type(a))
a = a+5
a = a+4.5
print(a)
print(type(a))
print(int(a))

print(s[0])
print(s[-1])
print(s[0:2])
print(2*s)
print(s + "jan")

if a>10:
    print("less than 10")
    a=a+1
elif a >20:
    print("greater than 20")
elif a<0:
    print("less than 0")
else:
    print("none")


for i in range(1,11):
    print(i)

for k in s:
    print(k)

print("******************")
while a <25:
    print("salam")
    a=a+1

def mysum(a,b):
    return a+b
print(mysum(10,20))
print("####################")

mylist=[1,2,3,4,"salam",[5,6,7]]
print(mylist)
print(mylist[0])