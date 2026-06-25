import os
import pandas as pd
from datetime import datetime

def calculate_age(birth_date_str):
    """Обчислює кількість повних років на поточну дату."""
    today = datetime.today()
    birth_date = datetime.strptime(birth_date_str, '%Y-%m-%d')
    age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    return age

def process_to_xlsx():
    csv_filename = "employees.csv"
    xlsx_filename = "employees.xlsx"
    
    # 1. Перевірка наявності та читання CSV
    if not os.path.exists(csv_filename):
        print(f"Повідомлення: Файл {csv_filename} відсутній або проблеми при його відкритті.")
        return
        
    try:
        df = pd.read_csv(csv_filename, encoding='utf-8')
    except Exception as e:
        print(f"Повідомлення: Проблеми при відкритті файлу CSV ({e}).")
        return

    # 2. Розрахунок віку та додавання колонки після 'Дата народження'
    try:
        df['Вік'] = df['Дата народження'].apply(calculate_age)
        
        # Переставляємо колонку "Вік" для правильної структури
        cols = list(df.columns)
        idx = cols.index('Дата народження') + 1
        cols.insert(idx, cols.pop(cols.index('Вік')))
        df = df[cols]
        
        # 3. Розподіл по категоріях
        df_younger_18 = df[df['Вік'] < 18]
        df_18_45      = df[(df['Вік'] >= 18) & (df['Вік'] <= 45)]
        df_45_70      = df[(df['Вік'] > 45) & (df['Вік'] <= 70)]
        df_older_70   = df[df['Вік'] > 70]
        
        # 4. Запис в XLSX з декількома аркушами
        with pd.ExcelWriter(xlsx_filename, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name="all", index=False)
            df_younger_18.to_excel(writer, sheet_name="younger_18", index=False)
            df_18_45.to_excel(writer, sheet_name="18-45", index=False)
            df_45_70.to_excel(writer, sheet_name="45-70", index=False)
            df_older_70.to_excel(writer, sheet_name="older_70", index=False)
            
        print("Ok")
        
    except Exception as e:
        print(f"Повідомлення про неможливість створення XLSX файлу. Причина: {e}")

if __name__ == "__main__":
    process_to_xlsx()