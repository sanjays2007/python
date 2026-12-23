#accessing a dict

a={'name':'Arun','dep':'IT','age':'18'}

for i in a:
    print(a) #key

for i in a:
    print(a[i])  #value

for i in a.values():
    print(i)  #value

for key,value in a.items():
    print(key,":",value)  #both key and value
