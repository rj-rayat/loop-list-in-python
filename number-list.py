for i in range(1, 5):
    print(i)


numbers = list(range(1,11))
print(numbers)

evenNumber =list(range(2, 11, 2))
print(evenNumber)

count = []
for i in range(1, 11):
    square = i ** 2;
    count.append(square)

print(count)

digits = list(range(1, 11));
max = max(digits)
min = min(digits)
print(max, min)

squares = [value ** 2 for value in (range(1, 11))]
print(squares)
