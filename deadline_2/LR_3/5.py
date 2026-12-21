import string

word_stats = {}
print("Вводите текст (пустая строка для завершения):")

while True:
    line = input()
    if line == "":
        break
    
    cleaned_line = line.lower().translate(str.maketrans("", "", string.punctuation))
    for word in cleaned_line.split():
        word_stats[word] = word_stats.get(word, 0) + 1

print("Статистика слов:", word_stats)
