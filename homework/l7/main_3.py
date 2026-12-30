my_dict = {}

while True:
    title = input("\nEnter your favorite fruit: ")
    if title == "stop":
        print(my_dict)
        break
    elif title in my_dict:
        my_dict.update({title: (my_dict[title] + 1)})
    else:
        my_dict.setdefault(title, 1)
