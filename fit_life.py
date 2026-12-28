# 1. Знакомство
# TODO: Спроси у пользователя имя и сохрани в переменную user_name
# TODO: Спроси возраст и сохрани в переменную user_age
# (не забудь преобразовать в число)
user_name = input("Как Вас зовут? ")
user_age = int(input("Сколько Вам лет? "))

# 2. Сбор данных
# TODO: Запроси вес (в кг) и сохрани в user_weight (тип float)
# TODO: Запроси рост (в метрах, например 1.75)
# и сохрани в user_height (тип float)
user_weight = float(input("Укажите Ваш вес в килограммах: "))

while True:
    height_input = input("Укажите Ваш рост в метрах, например 1.75: ")
    clean_input = height_input.strip().replace(',', '.')
    try:
        user_height = float(clean_input)
        if 0.5 <= user_height <= 3:
            break
        else:
            print("Пожалуйста, введите число, "
                 "например 1.75 или 1,75, а не буквы.")
    except ValueError:
        print("Ошибка: введите число (например 1.75)")

# 3. Логика расчётов (Функции как «чёрный ящик»:
# используем арифметику)
# Формула ИМТ: вес разделить на (рост в квадрате)
# TODO: Рассчитай bmi (Индекс массы тела)
bmi = user_weight / (user_height ** 2)
rounded_bmi = round(bmi, 1)

# Подсчёт воды: вес * 30 мл
# TODO: Рассчитай water_needed
WATER_PER_KG = 30 / 1000  # 30 мл на каждый кг веса
water_needed_ml = user_weight * WATER_PER_KG
rounded_water_needed_ml = round(water_needed_ml, 1)

# 4. Вывод красивого результата
# TODO: Используй f-строку, чтобы вывести приветствие
# TODO: Выведи возраст, ИМТ (округлённый до 1 знака) и норму воды.
print(f"Отчёт для пользователя {user_name} ({user_age} г.)")
print(f"Ваш Индекс Массы Тела = {rounded_bmi}")
print(f"Рекомендуемая норма воды: {rounded_water_needed_ml} л в день:\n")
print("Расчёт окончен. Будьте здоровы!")
