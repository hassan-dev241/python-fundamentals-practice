# mylist = [1, 2, 3, 4, 4]
# print(type(mylist))
# print(mylist[0])
# print(len(mylist))
# mylist.append(10)
# print(mylist)

#remove item from the list
# mylist.remove(4)
# print(mylist)
#remove at specific index
# mylist.pop()
# print(mylist)

# mylist.pop(2)
# print(mylist)

# del mylist[0]
# print(mylist)

# mylist.clear()
# print(mylist)

fruits_list = ["Banana", "appel", "orange", "kiwi"]
# print(fruits_list)
# fruits_list.append("Kiwi")
# print(fruits_list)

# mylist.extend(fruits_list)
# print(mylist)

#list comprehesion
new_list = []
for x in fruits_list:
    if 'a' in x:
        new_list.append(x)
        
print(new_list)

# new_list = [x for x in fruits_list if 'a' in x]
# print(new_list)

# ranging_list = [x for x in range(11)]
# print(ranging_list)
# print(ranging_list[0:5])
# print(ranging_list[5:])
# print(ranging_list[:])

