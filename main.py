import numpy as np
import pandas as pd
import math as mt
import matplotlib.pyplot as plt

# =====================================================================
# 1. ФУНКЦІЯ ПАРСИНГУ РЕАЛЬНИХ ДАНИХ (Ощадбанк)
# =====================================================================
def file_parsing(File_name, Data_name):
    # Читаємо Excel файл
    d = pd.read_excel(File_name)
    
    # Витягуємо потрібну колонку
    values = d[Data_name].values
    
    S_real = np.zeros(len(values))
    for i in range(len(values)):
        S_real[i] = values[i]
        
    return S_real

# =====================================================================
# 2. ФУНКЦІЇ ГЕНЕРАЦІЇ ВИПАДКОВИХ ВЕЛИЧИН (ШУМУ)
# =====================================================================
def random_norm(dm, dsig, n):
    """Нормальний закон розподілу"""
    S = np.random.normal(dm, dsig, n)
    return S

def random_uniform(low, high, n):
    """Рівномірний закон розподілу"""
    S = np.random.uniform(low, high, n)
    return S

# =====================================================================
# 3. ФУНКЦІЇ ІДЕАЛЬНОГО ТРЕНДУ
# =====================================================================
def trend_linear(n):
    """Лінійна модель: y(t) = a0 + a1*t"""
    S0 = np.zeros(n)
    for i in range(n):
        S0[i] = 0.005 * i  # Коефіцієнт підібрано для наочності
    return S0

def trend_quadratic(n):
    """Квадратична модель: y(t) = a0 + a1*t + a2*t^2"""
    S0 = np.zeros(n)
    for i in range(n):
        S0[i] = 0.0000005 * i * i
    return S0

# =====================================================================
# 4. ФУНКЦІЯ РОЗРАХУНКУ СТАТИСТИЧНИХ ХАРАКТЕРИСТИК
# =====================================================================
def stat_characteristics(data, text_label):
    mean_val = np.mean(data)
    var_val = np.var(data)
    std_val = mt.sqrt(var_val)
    
    print(f'------------ {text_label} -------------')
    print(f'Математичне сподівання = {mean_val:.4f}')
    print(f'Дисперсія = {var_val:.4f}')
    print(f'Середньоквадратичне відхилення (СКВ) = {std_val:.4f}')
    print('-----------------------------------------------------\n')
    
    # Побудова гістограми
    plt.figure(figsize=(8, 4))
    plt.hist(data, bins=30, facecolor="blue", alpha=0.7, edgecolor='black')
    plt.title(f'Гістограма розподілу: {text_label}')
    plt.grid(True)
    plt.show()

# =====================================================================
# 5. ФУНКЦІЯ ВІДОБРАЖЕННЯ ГРАФІКІВ (ТРЕНД + ШУМ)
# =====================================================================
def plot_data(trend, noisy_data, title):
    plt.figure(figsize=(10, 5))
    plt.plot(noisy_data, label='Дані з шумом', color='lightgray', alpha=0.8)
    plt.plot(trend, label='Ідеальний тренд', color='red', linewidth=2)
    plt.title(title)
    plt.legend()
    plt.grid(True)
    plt.show()

# =====================================================================
# ГОЛОВНИЙ БЛОК ВИКОНАННЯ
# =====================================================================
if __name__ == '__main__':
    # Параметри вибірки
    n = 10000  # Об'єм вибірки
    
    # --- СИНТЕЗ МОДЕЛЕЙ ---
    print("=== ЕТАП 1: СИНТЕЗ МОДЕЛЕЙ ТА АНАЛІЗ ШУМУ ===")
    
    # 1. Нормальний шум та квадратичний тренд
    dm, dsig = 0, 5
    noise_norm = random_norm(dm, dsig, n)
    trend_quad = trend_quadratic(n)
    data_norm_quad = trend_quad + noise_norm
    
    plot_data(trend_quad, data_norm_quad, 'Квадратична модель + Нормальний шум')
    stat_characteristics(noise_norm, 'Шум (Нормальний розподіл)')
    
    # 2. Рівномірний шум та лінійний тренд
    low, high = -10, 10
    noise_uniform = random_uniform(low, high, n)
    trend_lin = trend_linear(n)
    data_uniform_lin = trend_lin + noise_uniform
    
    plot_data(trend_lin, data_uniform_lin, 'Лінійна модель + Рівномірний шум')
    stat_characteristics(noise_uniform, 'Шум (Рівномірний розподіл)')

    # --- АНАЛІЗ РЕАЛЬНИХ ДАНИХ ---
    print("=== ЕТАП 2: АНАЛІЗ РЕАЛЬНИХ ДАНИХ (ОЩАДБАНК) ===")
    file_name = 'Oschadbank (USD).xls'
    
    try:
        # За твоїм варіантом (5) потрібно 3 показники. 
        # У файлі зазвичай є колонки 'Купівля', 'Продаж', 'КурсНбу'
        
        # 1. Купівля
        data_buy = file_parsing(file_name, 'Купівля')
        plt.plot(data_buy, color='green')
        plt.title('Реальні дані: Купівля USD')
        plt.grid(True)
        plt.show()
        stat_characteristics(data_buy, 'Ощадбанк - Купівля USD')
        
        # 2. Продаж
        data_sell = file_parsing(file_name, 'Продаж')
        plt.plot(data_sell, color='orange')
        plt.title('Реальні дані: Продаж USD')
        plt.grid(True)
        plt.show()
        stat_characteristics(data_sell, 'Ощадбанк - Продаж USD')
        
        # 3. Курс НБУ
        data_nbu = file_parsing(file_name, 'КурсНбу')
        plt.plot(data_nbu, color='purple')
        plt.title('Реальні дані: Курс НБУ USD')
        plt.grid(True)
        plt.show()
        stat_characteristics(data_nbu, 'Ощадбанк - Курс НБУ')
        
    except Exception as e:
        print(f"Помилка при читанні файлу {file_name}. Переконайся, що він лежить у тій самій папці, що і скрипт.")
        print(f"Текст помилки: {e}")