import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# 1. ФОРМУЛЫ
def compute_L(L_path, L_personnel, L_infra):
    """Ограничения (2)"""
    return L_path * L_personnel * L_infra

def compute_R(R_tech, R_nat, R_human, R_econ):
    """Риски (4)"""
    return R_tech + R_nat + R_human + R_econ + 1.0

def compute_Pr(Lc, velocity, S, t_work):
    """Производительность (3)"""
    if t_work == 0:
        return 0.0
    return (Lc * velocity * S * 24) / t_work

def compute_fuel_cost(velocity, t_work, V_fuel_l_per_100km, fuel_price):
    """Годовой расход топлива (9)"""
    km_per_day = velocity * t_work
    km_per_year = km_per_day * 365
    liters_per_km = V_fuel_l_per_100km / 100.0
    return liters_per_km * km_per_year * fuel_price

def compute_crew_cost(crew_count, crew_monthly_salary):
    """Годовые затраты на персонал"""
    return crew_count * crew_monthly_salary * 12

def compute_infrastructure_cost(node_cost, road_cost_per_km, S):
    """Инвестиции в инфраструктуру (8)"""
    return node_cost + road_cost_per_km * S

def compute_revenue(velocity, t_work, S, Lc, price_per_ton_km, tax_rate):
    """Выручка (6)"""
    trips_per_year = (velocity * t_work * 365) / S if S > 0 else 0
    tons_per_year = Lc * trips_per_year
    gross = tons_per_year * price_per_ton_km
    return gross * (1 - tax_rate)

def compute_investment(vehicle_fleet_cost, infra_cost, E, fuel_cost, crew_cost):
    """Инвестиции I (7)"""
    return (vehicle_fleet_cost + infra_cost) * E + (fuel_cost + crew_cost)

def compute_Mb(Pr, Re, I, L, R):
    """Итоговый показатель M_b = (Pr * Re) / (L * R * I)"""
    denominator = L * R * I
    if denominator == 0:
        return 0.0
    return (Pr * Re) / denominator

# 2. Определение базовых параметров для каждого вида

base_params = {
    'Автомобили': {
        'L_path': 2, 'L_personnel': 1, 'L_infra': 2,
        'R_tech': 0.10, 'R_nat': 0.05, 'R_human': 0.30, 'R_econ': 0.10,
        'Lc': 28.0, 'velocity': 30.0, 'S': 380.0, 't_work': 8.0,
        'V_fuel': 40.0, 'fuel_price': 85.0,
        'crew_count': 1, 'crew_salary': 200000,
        'node_cost': 200_000_000, 'road_cost_per_km': 37000000, 
        'price_per_ton_km': 49.0, 'tax_rate': 0.2,
        'n_vehicles': 1, 'vehicle_cost': 9_000_000,
        'special': None   
    },
    'Речной': {
        'L_path': 3, 'L_personnel': 2, 'L_infra': 2,
        'R_tech': 0.10, 'R_nat': 0.50, 'R_human': 0.03, 'R_econ': 0.05,
        'Lc': 500.0, 'velocity': 7.5, 'S': 772.0, 't_work': 8.0,
        'V_fuel': 167.0, 'fuel_price': 85.0,
        'crew_count': 6, 'crew_salary': 200000,
        'node_cost': 300_000_000, 'road_cost_per_km': 0,
        'price_per_ton_km': 3.0, 'tax_rate': 0.2,
        'n_vehicles': 1, 'vehicle_cost': 100_000_000,
        'special': {'m': 2, 'wagon_cost': 80_000_000}   
    },
    'Железная дорога': {
        'L_path': 3, 'L_personnel': 2, 'L_infra': 2,
        'R_tech': 0.10, 'R_nat': 0.05, 'R_human': 0.30, 'R_econ': 0.05,
        'Lc': 40.0, 'velocity': 26.66666, 'S': 380.0, 't_work': 8.0,
        'V_fuel': 300.0, 'fuel_price': 40.0,
        'crew_count': 2, 'crew_salary': 150000,
        'node_cost': 200_000_000, 'road_cost_per_km': 67000000, 
        'price_per_ton_km': 11.0, 'tax_rate': 0.2,
        'n_vehicles': 1, 'vehicle_cost': 6_000_000,
        'special': {'m': 10, 'wagon_cost': 3_000_000}
    },
    'Авиация': {
        'L_path': 1, 'L_personnel': 3, 'L_infra': 3,
        'R_tech': 0.20, 'R_nat': 0.20, 'R_human': 0.10, 'R_econ': 0.20,
        'Lc': 60.0, 'velocity': 126.5, 'S': 259.0, 't_work': 6.0,
        'V_fuel': 130.0, 'fuel_price': 48.0,
        'crew_count': 4, 'crew_salary': 350000,
        'node_cost': 2_100_000_000, 'road_cost_per_km': 0,
        'price_per_ton_km': 150.0, 'tax_rate': 0.2,
        'n_vehicles': 1, 'vehicle_cost': 5_000_000_000,
        'special': None
    },
    'Дирижабли': {
        'L_path': 1, 'L_personnel': 3, 'L_infra': 3,
        'R_tech': 0.20, 'R_nat': 0.30, 'R_human': 0.10, 'R_econ': 0.20,
        'Lc': 100.0, 'velocity': 65.0, 'S': 259.0, 't_work': 8.0,
        'V_fuel': 80.0, 'fuel_price': 48.0,
        'crew_count': 4, 'crew_salary': 350000,
        'node_cost': 2_100_000_000, 'road_cost_per_km': 0,
        'price_per_ton_km': 150.0, 'tax_rate': 0.2,
        'n_vehicles': 1, 'vehicle_cost': 5_000_000_000,
        'special': None
    }
}

# 3. Функции расчёта оценки для одного набора параметров


def calculate_Mb_for_params(params):
    # Общие расчёты
    L = compute_L(params['L_path'], params['L_personnel'], params['L_infra'])
    R = compute_R(params['R_tech'], params['R_nat'], params['R_human'], params['R_econ'])
    Pr = compute_Pr(params['Lc'], params['velocity'], params['S'], params['t_work'])
    
    # Корректировка для речного и ЖД (составы)
    if params['special'] is not None:
        m = params['special']['m']
        wagon_cost = params['special']['wagon_cost']
        effective_Lc = params['Lc'] * m
        fleet_cost = params['n_vehicles'] * params['vehicle_cost'] + m * wagon_cost
    else:
        effective_Lc = params['Lc']
        fleet_cost = params['n_vehicles'] * params['vehicle_cost']
    
    # Инфраструктура 
    infra_cost = compute_infrastructure_cost(params['node_cost'], params['road_cost_per_km'], params['S'])
    fuel_cost = compute_fuel_cost(params['velocity'], params['t_work'], params['V_fuel'], params['fuel_price'])
    crew_cost = compute_crew_cost(params['crew_count'], params['crew_salary'])
    
    # Выручка 
    Re = compute_revenue(params['velocity'], params['t_work'], params['S'],
                         effective_Lc, params['price_per_ton_km'], params['tax_rate'])
    
    # Инвестиции
    I = compute_investment(fleet_cost, infra_cost, params.get('E', 0.05),
                           fuel_cost, crew_cost)
    
    Mb = compute_Mb(Pr, Re, I, L, R)
    return Mb


# 4. Монте-Карло 


def monte_carlo_simulation(transport_name, base_params, n_iter=10000, cv=0.1):
    """
    Генерирует n_iter выборок параметров с вариацией cv (коэффициент вариации)
    и возвращает массив значений M_b.
    Для целочисленных параметров (L_path, L_personnel, L_infra, m) использует
    дискретное распределение (с вероятностью 0.7 остаётся базовое, 0.3 – соседнее).
    """
    results = np.zeros(n_iter)
    p = base_params.copy()
    
    # параметры вариации (базовые)
    continuous_keys = ['Lc', 'velocity', 'S', 't_work', 'V_fuel', 'fuel_price',
                       'crew_salary', 'node_cost', 'road_cost_per_km',
                       'price_per_ton_km', 'tax_rate', 'vehicle_cost',
                       'R_tech', 'R_nat', 'R_human', 'R_econ']
    # Для специальных параметров (m, wagon_cost)
    special_keys = []
    if p['special'] is not None:
        special_keys = ['m', 'wagon_cost']
    
    for i in range(n_iter):
        #  базовые параметры
        params = {}
        for k, v in p.items():
            if k == 'special' and v is not None:
                params[k] = v.copy()
            else:
                params[k] = v
        
        #  непрерывные параметры 
        for key in continuous_keys:
            if key in params:
                mu = np.log(params[key])
                sigma = cv  # коэффициент вариации в лог-нормальном приближении
                params[key] = np.random.lognormal(mean=mu, sigma=sigma)
        
        #  целочисленные ограничения (L_path, L_personnel, L_infra)
        for key in ['L_path', 'L_personnel', 'L_infra']:
            base_val = params[key]
            # С вероятностью 0.7 оставляем базовое, иначе смещаем на ±1 (в пределах 1..3)
            if np.random.rand() < 0.3:
                delta = np.random.choice([-1, 1])
                new_val = base_val + delta
                if 1 <= new_val <= 3:
                    params[key] = new_val
        
        #  специальные параметры
        if params['special'] is not None:
            # m (целое, минимум 1)
            if np.random.rand() < 0.3:
                delta_m = np.random.choice([-1, 1])
                new_m = params['special']['m'] + delta_m
                if new_m >= 1:
                    params['special']['m'] = new_m
            # wagon_cost – непрерывный
            if 'wagon_cost' in params['special']:
                mu = np.log(params['special']['wagon_cost'])
                params['special']['wagon_cost'] = np.random.lognormal(mean=mu, sigma=cv)
        
        # Фиксированный норматив эффективности E 
        params['E'] = 0.05
        if np.random.rand() < 0.5:
            params['E'] = np.random.uniform(0.04, 0.06)
        
        # Расчёт
        results[i] = calculate_Mb_for_params(params)
    
    return results


# 5. Запуск симуляции и визуализация

np.random.seed(42)   # для воспроизводимости
N_SIM = 100000

sim_results = {}
for name in base_params.keys():
    print(f"Симуляция для {name}...")
    sim_results[name] = monte_carlo_simulation(name, base_params[name], n_iter=N_SIM, cv=0.1)

# Построение графиков
plt.figure(figsize=(12, 6))
data_to_plot = [sim_results[name] for name in base_params.keys()]
plt.boxplot(data_to_plot, labels=base_params.keys())
plt.yscale('log')
plt.title('Распределение M_b (логарифмическая шкала)')
plt.ylabel('M_b')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()

# Гистограммы
fig, axes = plt.subplots(2, 3, figsize=(15, 10))
axes = axes.flatten()
for idx, name in enumerate(base_params.keys()):
    ax = axes[idx]
    ax.hist(sim_results[name], bins=50, density=True, alpha=0.7, label=name)
    ax.set_title(name)
    ax.set_xlabel('M_b')
    ax.set_ylabel('Плотность')
    ax.grid(True)
axes[-1].set_visible(False)
plt.tight_layout()
plt.show()

# Статистика
stats_df = pd.DataFrame(index=base_params.keys(),
                        columns=['mean', 'std', '5%', '50%', '95%'])
for name, arr in sim_results.items():
    stats_df.loc[name] = [np.mean(arr), np.std(arr),
                          np.percentile(arr, 5),
                          np.median(arr),
                          np.percentile(arr, 95)]

print("\n Статистика M_b по видам транспорта ")
print(stats_df.round(4))

# Вероятности превосходства
print("\n Вероятность, что M_b вида A > M_b вида B ")
names = list(base_params.keys())
prob_matrix = np.zeros((len(names), len(names)))
for i, nameA in enumerate(names):
    for j, nameB in enumerate(names):
        prob = np.mean(sim_results[nameA] > sim_results[nameB])
        prob_matrix[i, j] = prob

prob_df = pd.DataFrame(prob_matrix, index=names, columns=names)
print(prob_df.round(3))

# Вывод рекомендации
best_mean = stats_df['mean'].idxmax()
print(f"\nПо среднему значению M_b наилучший вид: {best_mean}")