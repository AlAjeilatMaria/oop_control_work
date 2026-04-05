class Student:

    def __init__(self, name, age):
        self._name = name
        self._age = age

    def get_name(self):
        return self._name

    def show_info(self):
        print(f"Ім'я: {self._name}")
        print(f"Вік: {self._age}")