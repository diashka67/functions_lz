def sum_digits(a):
    sum = 0
    while a > 0:
        d = a % 10
        sum += d
        a = a // 10
    return sum
def main():
    a = int(input('Введите число: '))
    summa = sum_digits(a)
    print('Сумма цифр числа: ', summa)

if __name__=='__main__':
    main()