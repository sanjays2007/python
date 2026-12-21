t=(10,20,30,40,50)
res=()
for i in range(len(t)-1,-1,-1):
    res = res + (t[i],)

print(res)