class Starperka:
    def __init__(self):
        self.height = int(input("Який зріст бабусі "))
        self.weight = int(input("Яка вага у бабусі "))
class Mama(Starperka):
    def __init__(self):
        super().__init__()
        self.age = int(input("Скільки років мамі "))
class Dochka(Mama):
    def __init__(self):
        super().__init__()
        self.name = "Дочка Олена"
        self.age = self.age - 20
dytyna = Dochka()
if dytyna.age < 0:
    print("Олена ще не народилася")
else:
    print("Ім'я", dytyna.name)
    print("Зріст Олени:", dytyna.height)
    print("Вага Олени:",dytyna.weight)
    print("Олені", dytyna.age)