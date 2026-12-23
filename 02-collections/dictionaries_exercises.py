#dictionary: ordered, changeable, do not allow duplicates 

my_dict = {
    "name":"Hassan",
    "age":31,
    "age":32,
}

print(my_dict)
print(len(my_dict))
print(type(my_dict))


#accessing items
print(my_dict["name"])
print(my_dict["age"])

new_dict = {
    "name":"Hassan",
    "age":31,
    "color": ["red", "green", "yellow"],
    "family":{"Ali", "Alaa", "Zeinab"},
}

print(new_dict)
new_dict["name"] = "sarah"
print(new_dict)

new_dict.update({"name":"Hassan",
    "age":31,
    "color": ["red", "green", "yellow"],
    "family":{"Ali", "Alaa", "Zeinab"},
    "city":"Bintjbei"})
print(new_dict)
new_dict.update({"city":"Aramon"})
print(new_dict)

new_dict["city"] = "barja"
print(new_dict)

new_dict["country"] = "Lebanon"
print(new_dict)

new_dict.pop("age")
print(new_dict)

del new_dict["city"]
print(new_dict)

new_dict.clear()
print(new_dict)
