def func():
    radius = float(input("Введите радиус круг: "))
    S=3.14*radius*radius
    l = 2*3.14*radius
    print('Площадь круга:',S, '\nДлина окружности:', l)
def main():
    func()
if __name__=='__main__':
    main()