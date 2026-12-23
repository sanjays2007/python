t = (10, 20, 30, 20, 40, 20, 10, 10)
# freq = {}

# for i in t:
#     freq[i]=freq.get(i,0)+1

# max_count = 0
# max_element = None

# for i in freq:
#     if freq[i] > max_count:
#         max_count = freq[i]
#         max_element = i

# print(max_element)  

res=0
max=0

for i in t:
    c=0
    for j in t:
        if i==j:
            c+=1

    if c > max:
        max=c
        res=i

print(res,max)

