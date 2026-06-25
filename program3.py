import os
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

def calculate_age(birth_date_str):
    today = datetime.today()
    birth_date = datetime.strptime(birth_date_str, '%Y-%m-%d')
    return today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))

def get_age_category(age):
    if age < 18:
        return "younger_18"
    elif 18 <= age <= 45:
        return "18-45"
    elif 45 < age <= 70:
        return "45-70"
    else:
        return "older_70"

def analyze_data():
    csv_filename = "employees.csv"
    
    if not os.path.exists(csv_filename):
        print(f"Повідомлення: Файл {csv_filename} відсутній або проблеми при відкритті.")
        return
        
    try:
        df = pd.read_csv(csv_filename, encoding='utf-8')
        print("Ok")
    except Exception as e:
        print(f"Повідомлення: Проблеми при відкритті файлу CSV. ({e})")
        return

    # Додаємо категорії віку
    df['Вік'] = df['Дата народження'].apply(calculate_age)
    df['Категорія віку'] = df['Вік'].apply(get_age_category)
    
    categories_order = ["younger_18", "18-45", "45-70", "older_70"]

    # --- 1. Статистика за статтю ---
    gender_counts = df['Стать'].value_counts()
    print("\n=== Розподіл за статтю ===")
    print(gender_counts.to_string())
    
    # --- 2. Статистика за віковими категоріями ---
    age_counts = df['Категорія віку'].value_counts().reindex(categories_order, fill_value=0)
    print("\n=== Розподіл за віковими категоріями ===")
    print(age_counts.to_string())
    
    # --- 3. Статистика статі всередині вікових категорій ---
    gender_age_counts = df.groupby(['Категорія віку', 'Стать']).size().unstack(fill_value=0).reindex(categories_order, fill_value=0)
    print("\n=== Розподіл статі по вікових категоріях ===")
    print(gender_age_counts.to_string())

    # ================= ПОБУДОВА ДІАГРАМ =================
    
    # Діаграма 1: Кругова (Стать)
    plt.figure(figsize=(6, 6))
    plt.pie(gender_counts, labels=gender_counts.index, autopct='%1.1f%%', colors=['#3498db', '#e74c3c'], startangle=140)
    plt.title("Співвідношення статей співробітників")
    plt.show()

    # Діаграма 2: Стовпчикова (Вікові категорії)
    plt.figure(figsize=(8, 5))
    age_counts.plot(kind='bar', color='teal', edgecolor='black')
    plt.title("Кількість співробітників за віковими категоріями")
    plt.xlabel("Вікова категорія")
    plt.ylabel("Кількість людей")
    plt.xticks(rotation=0)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()

    # Діаграма 3: Групована стовпчикова (Стать + Вікова категорія)
    gender_age_counts.plot(kind='bar', figsize=(10, 6), edgecolor='black', color=['#3498db', '#e74c3c'])
    plt.title("Розподіл чоловіків та жінок за віковими категоріями")
    plt.xlabel("Вікова категорія")
    plt.ylabel("Кількість людей")
    plt.xticks(rotation=0)
    plt.legend(title="Стать")
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()

if __name__ == "__main__":
    analyze_data()