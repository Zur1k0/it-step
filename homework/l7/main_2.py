products = [
    {"cola": {"price": 1.5, "quantity": 10}},
    {"fanta": {"price": 2.5, "quantity": 5}},
    {"snickers": {"price": 3.5, "quantity": 12}},
    {"water": {"price": 4.5, "quantity": 8}},
    {"beer": {"price": 6.5, "quantity": 5}},
]

names = [key for dict in products for key in dict]

print(names)


cost = [
    qty * price
    for dict in products
    for product_val in dict.values()
    for qty, price in [product_val.values()]
]


print(sum(cost))
