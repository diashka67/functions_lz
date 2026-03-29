def even():
    a = int(input('Введите ваше число:'))
    if a %2 == 0:#остаток от деления на 2 показывает четность
        return print('число четное')
    else:
       return print('число нечетное')


def main():
    even()

if __name__ == '__main__':
    main()