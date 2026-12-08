lst=[0,1,0,3,0,12]
l=0
for i in range (len(lst)):
    if lst[i]!=0:
        lst[l],lst[i]=lst[i],lst[l]
        l+=1
print(lst)