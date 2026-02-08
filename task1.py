def power(a, x):
    result = 1
    for _ in range(x):
        result *= a
    return result


def input_natural(message):
    while True:
        try:
            value = input(message)

            num = float(value)  

            num = abs(int(num))  # Приводимо число до натурального аналогу, приміром -4.7 стане 4

            return num

        except ValueError:
            print("Потрібно ввести число!")




a = input_natural("Введіть a: ")
x = input_natural("Введіть x: ")

print("a^x =", power(a, x))
print("x^a =", power(x, a))