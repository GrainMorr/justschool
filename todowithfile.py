import os 

todo = []

if not os.path.exists("справи.txt"):
    with open("справи.txt", "w", encoding="utf-8") as file: 
        file.write("")
else: 
    with open("справи.txt", "r", encoding="utf-8") as file: 
        todo = file.readlines()

def print_list(my_list): 
    print("Ваш список завдань:")
    for i, item in enumerate(my_list, start=1):
        print(f"{i})", item)

def choise(): 
    print("Ваш список дій:")
    print("1. Додати завдання")
    print("2. Редагувати завдання")
    print("3. Переглянути завдання")
    print("4. Видалити завдання")
    print("5. Очистити завдання")

    return input("Оберіть дію: ")

choice = choise() 

def open_file(): 
    with open("справи.txt", "r", encoding="utf-8") as file: 
        return file.readlines()

def write_file(list):
    with open("справи.txt", "w", encoding="utf-8") as file: 
        file.writelines(list)

def number():
    return int(input("Оберіть номер завдання:"))

while choice in "12345": 
    if choice == "1": 
        todo = open_file()
        task = input("Введіть завдання: ") + "\n"
        todo.append(task)
        write_file(todo)
        print_list(todo)
    elif choice == "2": 
        todo = open_file()
        if len(todo) == 0: 
            print("Немає що редагувати")
        else: 
            print_list(todo)
            number_task = number()
            if number_task <= len(todo) and number_task > 0:
                new_task = input("Введіть нове завдання: ") + "\n"
                todo[number_task - 1] = new_task
                write_file(todo)
                print_list(todo)
            else: 
                print("Немає завдання з таким номером")
    elif choice == "3": 
        todo = open_file()
        if len(todo) == 0: 
            print("Ваш список порожній")
        else: 
            print_list(todo)
    elif choice == "4": 
        todo = open_file()
        if len(todo) == 0: 
            print("Ваш список порожній")
        else: 
            number_task = number()
            if 1 <= number_task <= len(todo): 
                del todo[number_task - 1]
                write_file(todo)
                print_list(todo)
            else: 
                print("Завдання не знайдено")
    elif choice == "5": 
        write_file("")
        print("Список завдань очищено")
        
    choice = choise()

print("До побачення")