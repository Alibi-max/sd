numbers = []
while True:
    b = int(input("Введите число для списка, если хотите закончить список нажмите 0: "))
    if b == 0:
        break
    if b % 2 != 0:
        numbers.append(b)
print(numbers)