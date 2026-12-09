import datetime  # Підключаємо стандартний модуль datetime для роботи з датами
# Зчитуємо дату народження з клавіатури: рік, місяць і день у трьох окремих рядках
year = int(input())
month = int(input())
day = int(input())
# Отримуємо поточну дату (рік, місяць, день) на момент виконання програми
today = datetime.date.today()
# Створюємо об'єкт дати народження на основі введених чисел
birth_date = datetime.date(year, month, day)
# Обчислюємо базову різницю років і віднімаємо 1, якщо день народження у поточному році ще не настав
age = today.year - birth_date.year - (
    (today.month, today.day) < (birth_date.month, birth_date.day)
)
# Виводимо обчислений вік на екран
print(age)