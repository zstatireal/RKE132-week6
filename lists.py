import random

list = ["Burger", "kartul", "sai", "moos", "kana"]
print(len(list))
print(list[0])
#list.append(["KFC", "rimi", "Burger"])
list.extend(["leib"])
list.insert(1, "kala")
list.pop(4)
list.remove("kartul")
for item in list.copy():
    if item == "leib":
        list.remove(item)
n = list.count("Burger")
print(n, list)

if "kala" in list:
    print("Yes")


list[list.index("kana")] = "bananas"
print(list)
list.sort()
list.reverse()
print(random.choice(list))