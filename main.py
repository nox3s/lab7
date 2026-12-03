#объявление функции
"""def count_words(text: str) -> int:
    #Подсчитывает кол-во слов в тексте.
    return len(text.split())

#использвоние функции
text = input("Введите текст: ")
print(f"Количество слов: {count_words(text)}")

#c учетом пунктуации
import re
#объявление функции
def counts_words_clean(text: str) -> int:
    #Подсчитывает слова, игнорируя пунктуацию.
    words = re.findall(r'\b\w+\b', text)
    return len(words)

#использование двух функций 
text1 = "Привет, мир! Как дела?"
print(f"Слов (с пунктуацией): {count_words(text)}")
print(f"Слов (без пунктуации): {counts_words_clean(text)}")"""

#Задание 2
#импорт библиотеки
import re
def is_palindrome(text: str) -> bool:
    """Проверяет, является ли текст палиндромом."""
    # Очистка: только буквы и цифры, нижний регистр
    cleaned = re.sub('[^\\w]', '', text.lower())
    # Проверяем, равен ли текст своему обратному варианту
    return cleaned == cleaned[::-1]

#тесты
tests = [
    "А роза упала на лапу Азора",
    "Madam? I'm Adam",
    "12321",
    "Hello, World!",
    "racecar"
]

for text in tests:
    result = "палиндром" if is_palindrome(text) else "не палиндром"
    print(f"'{text}' - {result}")