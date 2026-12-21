import string

text = input("Введите текст: ").lower()
cleaned_text = text.translate(str.maketrans("", "", string.punctuation))
unique_words = set(cleaned_text.split())

long_words = {word for word in unique_words if len(word) > 5}
has_keywords = "python" in unique_words or "programming" in unique_words

print(f"\nУникальные слова: {len(unique_words)}")
print(f"Длинные слова: {long_words}")
print(f"Найдены ключевые слова: {has_keywords}")
