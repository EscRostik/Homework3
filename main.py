class Human:
    def relax(self):
        print("Відпочиває бо людина")
class Worker(Human):
    def work(self):
        print("Працює, бо він працівник")
class Student(Human):
    def study(self):
        print("Вчиться, бо він учень")
class Workingstudent(Worker, Student):
    pass
Ivan = Workingstudent()

Ivan.work()
Ivan.study()
Ivan.relax()