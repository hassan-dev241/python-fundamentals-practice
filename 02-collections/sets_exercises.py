# sets: unchangable, unordered, no dublicate value

set1 = {1, 2, 3, 4, 4}
print(set1)
print(type(set1))
print(len(set1))

#add new item
set1.add(6)
print(set1)

fruits_set = {"Banana", "appel", "orange", "kiwi"}
set1.update(fruits_set)
print(set1)

#remove
set1.remove('Banana')
print(set1)
print(set1)
# set1.remove('grap')
# print(f"remove result", set1)
#discard
set1.discard('grap')
print(f"remove result", set1)

set1.pop()
print(set1)

set1.clear()
print(set1)

# del set1
# print(set1)
