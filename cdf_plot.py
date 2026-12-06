import numpy as np
from scipy.stats import norm
import matplotlib.pyplot as plt

fig, ax = plt.subplots(1, 1)

# Генерируем точки x
x = np.linspace(-5, 5, 100)

# Находим значения функции распределения
distribution = norm.cdf(x)

# Рисуем график
ax.plot(x, distribution, 'r-', lw=5, alpha=0.6)

# --- УЛУЧШЕНИЕ ВНЕШНЕГО ВИДА ---
ax.set_title('Функция распределения стандартного нормального закона')
ax.set_xlabel('Значение x')
ax.set_ylabel('Вероятность F(x)')
ax.grid(True, linestyle='--', alpha=0.6)
ax.axhline(0.5, color='blue', linestyle=':', alpha=0.7)
ax.axvline(0, color='blue', linestyle=':', alpha=0.7)

# --- СОХРАНЕНИЕ В ФАЙЛ ---
# dpi=300 — высокое разрешение (качество для печати и презентаций)
# bbox_inches='tight' — убирает лишние белые поля по краям
plt.savefig('normal_cdf_plot.png', dpi=300, bbox_inches='tight', transparent=True)

# Показываем график на экране
plt.show()