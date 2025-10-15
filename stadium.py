class Stadion:
    def __init__(self):
        self.nazvanie = ""
        self.data_otkrytiya = ""
        self.strana = ""
        self.gorod = ""
        self.vmestimost = 0

    def input(self):
        self.nazvanie = input("Введите название стадиона: ")
        self.data_otkrytiya = input("Введите дату открытия: ")
        self.strana = input("Введите страну: ")
        self.gorod = input("Введите город: ")
        self.vmestimost = int(input("Введите вместимость: "))

    def output(self):
        print("Информация о стадионе:")
        print("Название:", self.nazvanie)
        print("Дата открытия:", self.data_otkrytiya)
        print("Страна:", self.strana)
        print("Город:", self.gorod)
        print("Вместимость:", self.vmestimost, "человек")
