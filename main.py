# #объявление функции
# def count_words(text: str) -> int:
#     #Подсчитывает кол-во слов в тексте.
#     return len(text.split())

# #использвоние функции
# text = input("Введите текст: ")
# print(f"Количество слов: {count_words(text)}")

# #c учетом пунктуации
# import re
# #объявление функции
# def counts_words_clean(text: str) -> int:
#     #Подсчитывает слова, игнорируя пунктуацию.
#     words = re.findall(r'\b\w+\b', text)
#     return len(words)

# #использование двух функций 
# text1 = "Привет, мир! Как дела?"
# print(f"Слов (с пунктуацией): {count_words(text)}")
# print(f"Слов (без пунктуации): {counts_words_clean(text)}")

# #Задание 2
# #импорт библиотеки
# import re
# def is_palindrome(text: str) -> bool:
#     #Проверяет, является ли текст палиндромом.
#     # Очистка: только буквы и цифры, нижний регистр
#     cleaned = re.sub('[^\w]', '', text.lower())
#     # Проверяем, равен ли текст своему обратному варианту
#     return cleaned == cleaned[::-1]

# #тесты
# tests = [
#     "А роза упала на лапу Азора",
#     "Madam? I'm Adam",
#     "12321",
#     "Hello, World!",
#     "racecar"
# ]

# for text in tests:
#     result = "палиндром" if is_palindrome(text) else "не палиндром"
#     print(f"'{text}' - {result}")

# #задание 3
# #объявление функции
# def caesar_cipher(text: str, shift: int) -> str:
#     #Шифрует текст с помощью шифра Цезаря.
#     result = []
#     for char in text:
#         if char.isalpha():
#             # Определяем базу (A или a)
#             base = ord('A') if char.isupper() else ord('a')
#             shifted = (ord(char) - base + shift) % 26 + base
#             result.append(chr(shifted))
#         else:
#             result.append(char)  # Не изменяем не-буквы
#     return ''.join(result)
# #Шифрование
# original = "Hello, World!"
# encrypted = caesar_cipher(original, 3)
# print(f"Оригинал: {original}")
# print(f"Зашифрованный: {encrypted}")
# #Дешифрование
# decrypted = caesar_cipher(encrypted, -3)
# print(f"Расшифрованный: {decrypted}")

