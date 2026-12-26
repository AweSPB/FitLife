# Проект FitLife - MVP версия 1.0


# 1. Знакомство
# TODO: Спроси у пользователя имя и сохрани в переменную user_name
# TODO: Спроси возраст и сохрани в переменную user_age (не забудь преобразовать в число)
user_name = input('Как Вас зовут?:' ' ') 
user_age = int (input('Сколько Вам лет?:' ' '))

# 2. Сбор данных

# TODO: Запроси вес (в кг) и сохрани в user_weight (тип float)
# TODO: Запроси рост (в метрах, например 1.75) и сохрани в user_height (тип float)
user_weight = input ('Укажите Ваш вес киллограммах:' ' ')
user_weight = float(user_weight)
user_height = input ('Укажите Ваш ростов в метрах, например 1.75:' ' ')
user_height = float(user_height)


# 3. Логика расчетов (Функции как "черный ящик": используем арифметику)
# Формула ИМТ: вес разделить на (рост в квадрате)
# TODO: Рассчитай bmi (Индекс массы тела)
import math 
bmi = user_weight / (user_height ** 2)
rounded_bmi = round (bmi, 1)
# print(f'Ваш индекс тела = {rounded_bmi}')

# Подсчет воды: вес * 30 мл
# TODO: Рассчитай water_needed
WATER_PER_KG = 30/1000
# Так же можно посчитать без объявления константы, 
# water_needen_ml = user_weight * (30/1000)
water_needed_ml = user_weight * WATER_PER_KG
rounded_water_needed_ml = round (water_needed_ml,1)
# print (f'Рекомендуемая норма воды {water_needed_ml} в день')

# 4. Вывод красивого результата
# TODO: Используй f-строку, чтобы вывести приветствие, например: "Привет, Иван!"
# TODO: Выведи возраст, ИМТ (округленный до 1 знака) и норму воды.
print(f'Отчет для пользователя {user_name} ({user_age} г.)')
print(f'Ваш Индекс Массы Тела = {rounded_bmi}')
print (f'Рекомендуемая норма воды {rounded_water_needed_ml} л. в день')
print("\n" * 1)
print("Расчет окончен. Будьте здоровы!")