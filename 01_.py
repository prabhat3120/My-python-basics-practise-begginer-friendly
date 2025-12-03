a = str(input("Enter  Name A: "))    
a1 = int(input("Enter Marks: "))

b = str(input("Enter  Name B: "))    
b1 = int(input("Enter Marks: "))

c = str(input("Enter  Name C: "))
c1 = int(input("Enter Marks: "))

d = str(input("Enter  Name D: "))
d1 = int(input("Enter Marks: "))

e = str(input("Enter  Name E: "))
e1 = int(input("Enter Marks: "))

lis = {
    a:a1, b:b1, c:c1, d:d1, e:e1,
       }
print(lis)


if a1>b1:    
    print("Good",a, "\n Great marks" ,a1)
elif b1>a1:
    print("Good",b,"\n Great marks" ,b1)
elif a1>c1:
    print("Good",c, "\n Great marks" ,c1)
elif a1>d1:
    print("Good",d, "\n Great marks" ,d1)
elif a1>e1:
    print("Good",e, "\n Great marks" ,e1)
else:
    print("Good",a, "\n Great marks" , a1)
