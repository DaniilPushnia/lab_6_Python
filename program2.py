import urllib.parse
import pyperclip

def decode_url(encoded_url):
    decoded_url = urllib.parse.unquote(encoded_url)
    return decoded_url

def main():
    encoded_url = "https://uk.wikipedia.org/wiki/%D0%A8%D1%82%D1%83%D1%87%D0%BD%D0%B8%D0%B9_%D1%96%D0%BD%D1%82%D0%B5%D0%BB%D0%B5%D0%BA%D1%82"
    
    print("--- Програма 2: Декодування інтернет-посилань ---")
    print(f"Оригінальне закодоване посилання:\n{encoded_url}\n")
    
    decoded_url = decode_url(encoded_url)
    
    print(f"Розкодоване посилання (Формат I):\n{decoded_url}\n")
    
    try:
        pyperclip.copy(decoded_url)
        print("Успіх! Розкодоване посилання автоматично скопійовано до буфера обміну.")
        print("Спробуй натиснути Ctrl+V в будь-якому текстовому редакторі, щоб перевірити!")
    except Exception as e:
        print(f"Виникла помилка при копіюванні в буфер: {e}")

if __name__ == "__main__":
    main()