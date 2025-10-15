class Kniga:
    def __init__(self):
        self.nazvanie = ""
        self.god_izdaniya = 0
        self.izdanie = ""
        self.zhanr = ""
        self.avtor = ""
        self.tsena = 0.0

    def input(self):
        self.nazvanie = input("Введите название книги: ")
        self.god_izdaniya = int(input("Введите год издания: "))
        self.izdanie = input("Введите издателя: ")
        self.zhanr = input("Введите жанр: ")
        self.avtor = input("Введите автора: ")
        self.tsena = float(input("Введите цену: "))

    def output(self):
        print("Информация о книге:")
        print("Название:", self.nazvanie)
        print("Год издания:", self.god_izdaniya)
        print("Издатель:", self.izdanie)
        print("Жанр:", self.zhanr)
        print("Автор:", self.avtor)
        print("Цена:", self.tsena, "руб.")
