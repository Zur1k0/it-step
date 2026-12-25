persons = [
    ["Kelly", "Simpson", 26],
    ["Erika", "Stephens", 24],
    ["Cheryl", "Dunn", 30],
    ["Amy", "Larsen", 49],
    ["Christine", "Gordon", 23],
    ["Monica", "Huff", 38],
    ["David", "Nixon", 36],
    ["Cindy", "Escobar", 41],
    ["Cindy", "White", 33],
    ["Joel", "Hall", 43],
    ["Steven", "Winters", 28],
    ["Alex", "Cole", 68],
    ["Alex", "Smith", 32],
    ["Alex", "White", 42],
    ["Brittany", "Thompson", 18],
    ["Ernest", "Young", 43],
    ["Traci", "Wells", 38],
    ["Andrew", "Flores", 61],
    ["Christopher", "Lewis", 29],
    ["Kevin", "Willis", 57],
    ["Kayla", "Lucas", 28],
    ["Michelle", "Rush", 43],
    ["Thomas", "Mason", 37],
]


while True:
    name = input("\nშეიყვანეთ სახელი:")
    if name == "stop":
        break
    valid = [persons[i] for i in range(len(persons)) if persons[i][0] == name]
    if len(valid) > 0:
        surname = input("შეიყვანეთ გვარი:")
        if surname == "stop":
            break
        valid2 = [valid[i] for i in range(len(valid)) if valid[i][1] == surname]
        if len(valid2) > 0:
            print(valid2[0][2])
            break
        else:
            print("არ არის მოცემული გვარი")
    else:
        print("არ არის მოცემული სახელი")
