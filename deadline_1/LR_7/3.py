text = input("Введите текст: ")
word = input("Введите слово для поиска: ")

if word in text:
    count = text.count(word)
    print(f"Слово '{word}' есть в тексте. Количество вхождений: {count}")
else:
    print(f"Слова '{word}' нет в тексте.")
