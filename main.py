import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Завантаження даних з коректним кодуванням
file_path = 'Electric_Vehicle_Population_Data_changed(in).csv'
df = pd.read_csv(file_path, encoding='cp1251')

# 2. Очищення та попередня обробка
# Нормалізація назв брендів

df.loc[df['Make'].str.contains('TES', na=False), 'Make'] = 'TESLA'
# Робота з типом даних для року
df['Model Year'] = df['Model Year'].astype('Int64')

# Обробка ціни: примусове перетворення в число, пропуски стають NaN
df['Base MSRP'] = pd.to_numeric(df['Base MSRP'], errors='coerce')

# Видалення критичних пропусків (де немає локації чи марки)
df.dropna(subset=['County', 'City', 'Make', 'Model'], inplace=True)

# 3. Аналіз: Топ-10 марок
top_makes = df['Make'].value_counts().head(10)

# 4. Візуалізація
# Топ-10 марок
plt.figure(figsize=(12, 6))
sns.barplot(x=top_makes.index, y=top_makes.values, hue=top_makes.index, palette='viridis', legend=False)
plt.title('Топ-10 виробників електромобілів (за кількістю реєстрацій)')
plt.xlabel('Виробник')
plt.ylabel('Кількість реєстрацій')
plt.xticks(rotation=45)
plt.show()

# Топ-5 округів

top_counties = df['County'].value_counts().head(5)

plt.figure(figsize=(10, 5))
sns.barplot(x=top_counties.values, y=top_counties.index, hue=top_counties.index, palette='magma', legend=False)
plt.title('Топ-5 округів за кількістю реєстрацій')
plt.xlabel('Кількість реєстрацій')
plt.ylabel('Округ')
plt.show()

# збереження чистого файлу для подальшої роботи

df.to_csv('Cleaned_EV_Data.csv', index=False, encoding='utf-8-sig')
print("Дані успішно очищено та збережено у 'Cleaned_EV_Data.csv'.")
print(f"Кількість записів після очищення: {len(df)}")



