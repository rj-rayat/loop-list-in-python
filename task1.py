# pizzas = ['Chicken Pizza', 'Veg Pizza', 'Mutton Pizza'];
# for pizza in pizzas :
#     print(f"Wow I like this ${pizza}");

# odd = list(range(1, 11, 2))
# for o in odd :
#     print(o)


# count = 3
# for i in range(3, 31):
#     count = count * i
# print(count)


lists = list(value ** 3 for value in range(1, 11))
squares=[]
for l in lists:
    value = l ** 2
    squares.append(value)
print(lists)