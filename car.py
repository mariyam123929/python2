class Avtomobil:
    def __init__(self):
        self.model = ""
        self.god_vypuska = 0
        self.proizvoditel = ""
        self.obem_dvigatelya = 0.0
        self.tsvet = ""
        self.tsena = 0.0

    def input(self):
        self.model = input("Введите название модели: ")
        self.god_vypuska = int(input("Введите год выпуска: "))
        self.proizvoditel = input("Введите производителя: ")
        self.obem_dvigatelya = float(input("Введите объем двигателя (литры): "))
        self.tsvet = input("Введите цвет машины: ")
        self.tsena = float(input("Введите цену: "))

    def output(self):
        print("Информация об автомобиле:")
        print("Модель:", self.model)
        print("Год выпуска:", self.god_vypuska)
        print("Производитель:", self.proizvoditel)
        print("Объем двигателя:", self.obem_dvigatelya, "литров")
        print("Цвет:", self.tsvet)
        print("Цена:", self.tsena, "руб.")
