text = input("Введите текст: ")

words = {w.strip(".,!?;:").lower() for w in text.split()}

print(f"Уникальные слова: {len(words)}")

long_words = {w for w in words if len(w) > 5}
print(f"Длинные слова: {long_words}")

found = "python" in words or "programming" in words
print(f"Найдены ключевые слова: {found}")
