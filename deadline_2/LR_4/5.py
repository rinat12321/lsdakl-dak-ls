import string
from collections import Counter

print("Введите текст (для завершения нажмите Enter на пустой строке):")
lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

full_text = " ".join(lines).lower()
cleaned_text = full_text.translate(str.maketrans("", "", string.punctuation))
words = cleaned_text.split()

if words:
    longest_word = max(words, key=len)
    shortest_word = min(words, key=len)
    avg_len = sum(len(w) for w in words) / len(words)
    top_5 = Counter(words).most_common(5)

    print(f"Самое длинное слово: {longest_word}")
    print(f"Самое короткое слово: {shortest_word}")
    print(f"Средняя длина: {avg_len:.1f}")
    print(f"Топ-5 слов: {top_5}")
else:
    print("Текст не содержит слов.")
