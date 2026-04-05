class Database:

    def __init__(self, teacher_name, free_hours, booked):
        self._teacher_name = teacher_name   #Атрибут типу str
        self._free_hours = free_hours       #Атрибут типу int
        self._booked = booked               #Атрибут типу bool

    #получить имя преподавателя
    def get_teacher_name(self):
        return self._teacher_name

    #получить количество свободных часов
    def get_free_hours(self):
        return self._free_hours

    #получить статус
    def get_booked(self):
        return self._booked

    #изменить имя преподавателя
    def set_teacher_name(self, name):
        self._teacher_name = name

    #изменить количество часов
    def set_free_hours(self, hours):
        if hours >= 0:
            self._free_hours = hours

    #изменить статус записи
    def set_booked(self, booked):
        self._booked = booked

    #вывести информацию о консультации
    def show_info(self):
        print(f"Викладач: {self._teacher_name}")
        print(f"Доступні години консультації: {self._free_hours}")
        print(f"Час зайнятий: {self._booked}")

    #метод с использованием операторов
    def method(self):

        #проверка количества свободных часов
        if self._free_hours > 0:
            #есть свободные часы для записи
            #увеличить количество часов (унарный оператор)
            self._free_hours += 1

        else:
            #свободных часов нет
            #уменьшить количество часов (бинарный оператор)
            self._free_hours = self._free_hours - 1


#создание объектов
consultation1 = Database("Петренко", 3, False)
consultation2 = Database("Іваненко", 0, True)

#вывод информации
consultation1.show_info()
print()
consultation2.show_info()

#вызов метода
print("\nРобота методу:\n")
consultation1.method()
consultation1.show_info()