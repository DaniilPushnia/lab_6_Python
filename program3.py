import json

def main():

    students_data = {
        "Пушня": ["Даниїл", "Андрійович", 2005],
        "Шевченко": ["Тарас", "Григорович", 1814],
        "Франко": ["Іван", "Якович", 1856],
        "Косач": ["Лариса", "Петрівна", 1871],
        "Стус": ["Василь", "Семенович", 1938],
        "Костенко": ["Ліна", "Василівна", 1930],
        "Грушевський": ["Михайло", "Сергійович", 1866],
        "Хмельницький": ["Богдан", "Михайлович", 1595],
        "Сковорода": ["Григорій", "Савич", 1722],
        "Залужний": ["Валерій", "Федорович", 1973],
        "Вернадський": ["Володимир", "Іванович", 1863]
    }

    json_filename = 'data.json'

    with open(json_filename, 'w', encoding='utf-8') as file:
        json.dump(students_data, file, ensure_ascii=False, indent=4)
    
    print(f"Дані успішно записані у файл {json_filename}.")

    print("\n--- Читання даних з файлу ---")
    try:
        with open(json_filename, 'r', encoding='utf-8') as file:
            loaded_data = json.load(file)
            
            for surname, info in loaded_data.items():
                name = info[0]
                patronymic = info[1]
                year = info[2]
                print(f"Прізвище: {surname}, Ім'я: {name}, По батькові: {patronymic}, Рік народження: {year}")
                
    except FileNotFoundError:
        print(f"Помилка: Файл {json_filename} не знайдено.")

if __name__ == "__main__":
    main()