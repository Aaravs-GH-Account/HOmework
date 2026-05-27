perno=1
list1=[]
list2=[]
list3=[]
list4=[]
list5=[]
for i in range(20):
    a=int(input("What is Student Number "+str(perno)+"'s grade?"))
    list1.append(a)
    perno=perno+1
for i in list1:
    if i<=30:
        list2.append(i)
    if i>30 and i<70:
        list3.append(i)
    if i>=70:
        list4.append(i)
list5.append(list2)
list5.append(list3)
list5.append(list4)
print(list5)