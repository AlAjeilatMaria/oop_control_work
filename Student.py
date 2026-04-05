class Student:

    def __init__(self, name, age):
        self._name = name    # Атрибут типу str
        self._age = age      # Атрибут типу int

    #отримати ім'я
    def get_name(self):
        return self._name

    #вивести інформацію
    def show_info(self):
        print(f"Ім'я: {self._name}")
        print(f"Вік: {self._age}")