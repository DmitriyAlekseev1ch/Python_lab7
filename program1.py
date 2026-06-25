import csv
import random
from datetime import datetime, date
from faker import Faker

def generate_employees_csv():
    fake = Faker(locale='uk_UA')
    
    # Списки По батькові (по 22 варіанти для кожної статі)
    male_patronymics = [
        "Миколайович", "Васильович", "Іванович", "Петрович", "Олександрович",
        "Сергійович", "Володимирович", "Андрійович", "Дмитрович", "Олексійович",
        "Юрійович", "Богданович", "Ярославович", "Михайлович", "Віталійович",
        "Романович", "Олегович", "Ігорович", "Анатолійович", "Максимович",
        "Денисович", "Євгенович"
    ]
    
    female_patronymics = [
        "Миколаївна", "Василівна", "Іванівна", "Петрівна", "Олександрівна",
        "Сергіївна", "Володимирівна", "Андріївна", "Дмитрівна", "Олексіївна",
        "Юріївна", "Богданівна", "Ярославівна", "Михайлівна", "Віталіївна",
        "Романівна", "Олегівна", "Ігорівна", "Анатоліївна", "Максимівна",
        "Денисівна", "Євгенівна"
    ]

    total_records = 500
    male_count = int(total_records * 0.60)   # 300 чоловіків
    female_count = int(total_records * 0.40) # 200 жінок
    
    pool = []
    
    # Генерація чоловіків
    for _ in range(male_count):
        pool.append({
            'gender': 'Чоловіча',
            'first_name': fake.first_name_male(),
            'last_name': fake.last_name_male(),
            'patronymic': random.choice(male_patronymics)
        })
        
    # Генерація жінок
    for _ in range(female_count):
        pool.append({
            'gender': 'Жіноча',
            'first_name': fake.first_name_female(),
            'last_name': fake.last_name_female(),
            'patronymic': random.choice(female_patronymics)
        })
        
    # Перемішуємо в довільному порядку
    random.shuffle(pool)
    
    # Запис у файл CSV
    filename = "employees.csv"
    fields = [
        "№", "Прізвище", "Ім'я", "По батькові", "Стать", 
        "Дата народження", "Посада", "Місто проживання", 
        "Адреса проживання", "Телефон", "Електронна пошта"
    ]
    
    try:
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            
            start_date = date(1946, 1, 1)
            end_date = date(2011, 12, 31)
            
            for index, emp in enumerate(pool, start=1):
                birth_date = fake.date_between(start_date=start_date, end_date=end_date)
                
                writer.writerow({
                    "№": index,
                    "Прізвище": emp['last_name'],
                    "Ім'я": emp['first_name'],
                    "По батькові": emp['patronymic'],
                    "Стать": emp['gender'],
                    "Дата народження": birth_date.strftime('%Y-%m-%d'),
                    "Посада": fake.job(),
                    "Місто проживання": fake.city(),
                    "Адреса проживання": fake.street_address(),
                    "Телефон": fake.phone_number(),
                    "Електронна пошта": fake.free_email()
                })
        print("Ok. Файл 'employees.csv' успішно згенеровано (500 записів).")
    except Exception as e:
        print(f"Помилка при створенні файлу CSV: {e}")

if __name__ == "__main__":
    generate_employees_csv()