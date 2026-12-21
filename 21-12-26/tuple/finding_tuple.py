#find elements that appear only once

t = (10, 20, 30, 20, 40, 10, 50)
# freq = {}
# for item in t:
#     if item in freq:
#         freq[item] = freq[item] + 1
#     else:
#         freq[item] = 1

# for item in freq:
#     if freq[item] == 1:
#         print(item)

t = (10, 20, 30, 20, 40, 10, 50)

res = ()  
dup = ()  

for i in range(len(t)):
    if t[i] not in res:
        res = res + (t[i],)
    else:
        dup = dup + (t[i],)

op = ()
for item in res:
    if item not in dup:
        op = op + (item,)

print(op)

