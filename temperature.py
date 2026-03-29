def func(g):
    F = g * 1.8 + 32
    return F
def main():
    gr = float(input('Введите температуру по Цельсию: '))
    f = func(gr)
    print('Градусов по Фаренгуйту: ', f)
if __name__=='__main__':
    main()