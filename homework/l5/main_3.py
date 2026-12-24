amount = 50

banknote = [5, 10, 20]

insert = 0

while True:
    if amount > 0:
        print(f"\nგადასახადი თანხა: {amount}")
    if amount == 0:
        print("თქვენ გადაიხაეთ სრული თანხა")
        break
    if amount < 0:
        print(f"თქვენ გადაიხაეთ სრული თანხა. თქვენი ხურდა: {amount * -1} ლარი")
        break

    while True:
        insert = input("მოათავსეთ კუპიურა:")
        if insert.isdigit():
            insert = int(insert)
            if insert in banknote:
                amount -= insert
                break
            print("შეიტანეთ ვალიდური კუპიურა")
        else:
            print("Invalid input")
