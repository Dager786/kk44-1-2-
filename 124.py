n = input("Введіть кількість розділів (1-20): ")
if not n.isdigit():
    print("Помилка: потрібно ввести ціле число!")
    exit()
n = int(n)
if n <= 0 or n > 20:
    print("Помилка: число має бути від 1 до 20!")
    exit()
print("Оберіть метод сортування:")
print("1 - За зростанням (A → Я)")
print("2 - За спаданням (Я → A)")
print("3 - Без сортування")
method = input("Ваш вибір: ")
sections = []
for i in range(n):
    name = input(f"Введіть назву розділу №{i + 1}: ")
    sections.append(name)
sections = list(set(sections))
if method == "1":
    sections.sort()
elif method == "2":
    sections.sort(reverse=True)
print("\nРозділи документа:")
for i, name in enumerate(sections, start=1):
    print(f"{i}. {name}")