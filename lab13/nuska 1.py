def calculate_average(grades):
    # Бос списокқа проверка
    if not grades:
        return None

    try:
        total = 0
        for grade in grades:
            # Шекаралық проверка: баға 0-100 дейін болу керек
            if not (0 <= grade <= 100):
                raise ValueError("Баға 0-100 арасында болу керек")
            total += grade
        return total / len(grades)
    except ValueError as error:
        print("Ошибка:", error)
        return None
# Трассировкалар
print("1. Кәдімгі ввод:", calculate_average([70, 80, 90]))
print("2. Шекаралық ввод:", calculate_average([0, 100]))
print("3. Қателік значение:", calculate_average([120]))
print("4. Бос список:", calculate_average([]))
