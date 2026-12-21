t=(2,4,3,5,7,8,1,6)
target=9
for i in range(len(t)):
    for j in range(i+1,len(t)):
        if t[i]+t[j]==target:
            print(t[i],t[j],sep="+")
            
