'''
ООП - Объектно-ориентированное программирование
Класс - это чертеж - общее описание объекта
Включает в себя переменные и методы
Переменные объекта называются атрибутами -  это характеристики объекта
Методы класса - это функции - то что умеет делать объект. Вызываются через точку.

'''
#пишется класс  и название_класса
class Human:
    #конструктор класса Human, __init__() - это название функции, она есть в каждом класса
    # def Human(self) - в другом языке
    def __init__(self, height, age, first_name, last_name, nationality, signature):
        self.height = height #атрибут класса = параметру
        self.age = age
        self.first_name = first_name
        self.last_name = last_name
        self.nationality = nationality
        self.signature = signature
        print(f'Конструктор создал объект')
    #Сеттеры и Геттеры
    def setheight(self, pheight):
        self.height = pheight
        print(f'Рост изменен')
    def getheight(self):
        return self.height


#objhuman - название объекта, Human() - вызов конструктора с параметрами
objhuman1 = Human(180, 30, 'Jane', 'Smith', ['British'], 0x001)
objhuman1.setheight(179) # поменяли рост у objhuman1
print(f'НОвый рост {objhuman1.getheight()}')


print()
'''

Docker fast api postresql


Дан текстовый файл.
Необходимо создать новый файл и записать в него
следующую статистику по исходному файлу:
■ Количество символов;
■ Количество строк;
'''

with open('text.txt', 'r+', encoding='utf-8') as file:
    line = file.read()
    print(f'line {line}')
    l = len(line)
    print(f'l - длина файла {l}')
    file.seek(0) #сдвигаем курсор в самом изначальном файле на 0-ю позицию
    list1 = file.readlines()
    print(f'list1 {list1}')
    print(f'length list1 {len(list1)}')
    with open('file2.txt', 'w+', encoding='utf-8') as file2:
         file2.write(f'Кол-во символов {l}, \nКол-во строк {len(list1)} ') #1
         #tempstr = f'Кол-во символов {l}, \nКол-во строк {len(list1)} '  #2
         #file2.write(tempstr)






