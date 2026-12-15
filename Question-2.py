import re
l1=[]
items = ['goal', 'new', 'user', 'sit', 'eat', 'dinner']

for i in items:
    if re.search(r'e', i):
        continue
    else:
        l1.append(i)
print("Initial list of words:", items)
print("Final filtered list:", l1)