lst = ["a", "b", 2, 4, 2, "c", "j", 1, "b", "d", "c", 4, 1]

for el in lst[:]:
    cnt = lst.count(el)
    while cnt > 1:
        lst.remove(el)
        cnt = lst.count(el)


print(f"სია: {lst}")
