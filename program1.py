import re

def custom_sort_key(word):
    word_lower = word.lower()
    
    ukr_alphabet = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
    
    ukr_order = {char: idx for idx, char in enumerate(ukr_alphabet)}
    
    lat_alphabet = "abcdefghijklmnopqrstuvwxyz"
    lat_order = {char: idx for idx, char in enumerate(lat_alphabet)}
    
    key = []
    for char in word_lower:
        if char in ukr_order:
            key.append((0, ukr_order[char]))
        elif char in lat_order:
    
            key.append((1, lat_order[char]))
        else:
            key.append((2, ord(char)))
    return key

def main():
    print("=== ЧАСТИНА 1: Тест алгоритму на заданому списку ===")
    my_list = ['English', 'інформація', 'android', 'Windows', 'Добрий день', 'матриця', 'актова зала', 'біоресурси', 'єдиний', 'кава']
    
    print("Заданий список:")
    print(my_list)
    
    sorted_my_list = sorted(my_list, key=custom_sort_key)
    
    print("Відсортований список:")
    print(sorted_my_list)
    print("\n" + "="*60 + "\n")

    print("=== ЧАСТИНА 2: Обробка тексту з файлу text_data.txt ===")
    try:
        with open('text_data.txt', 'r', encoding='utf-8') as file:
            text = file.read()
    except FileNotFoundError:
        print("Файл text_data.txt не знайдено!")
        return

    print("--- Оригінальний текст ---")
    print(text)
    print("-" * 30)

    words = re.findall(r'\b\w+\b', text)

    unique_words = list(set(words))
    
    sorted_words = sorted(unique_words, key=custom_sort_key)

    print("--- Відсортований список слів з файлу ---")
    print(sorted_words)

if __name__ == "__main__":
    main()