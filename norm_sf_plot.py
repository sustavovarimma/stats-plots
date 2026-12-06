import numpy as np
from scipy.stats import norm
import matplotlib.pyplot as plt

# Настройка размера фигуры (в дюймах) и разрешения (dpi)
fig, ax = plt.subplots(1, 1, figsize=(8, 5), dpi=100)

# Генерируем точки x
x = np.linspace(-5, 5, 100)

# Строим график
ax.plot(x, norm.sf(x), 'r-', lw=5, alpha=0.6)

# Добавляем подписи и сетку
ax.set_xlabel('x')
ax.set_ylabel('sf(x) = P(X > x)')
ax.set_title('Функция выживания (survival function) стандартного нормального распределения')
ax.grid(True, alpha=0.3)

# --- СОХРАНЕНИЕ ГРАФИКА ---
# bbox_inches='tight' убирает лишние белые поля вокруг графика
# facecolor='white' делает фон белым (по умолчанию он может быть прозрачным)

# 1. Сохраняем в PNG (растр, для Word/PowerPoint)
plt.savefig('norm_sf_plot.png', dpi=300, bbox_inches='tight', facecolor='white')

# 2. Сохраняем в SVG (вектор, для качественной печати и презентаций)
plt.savefig('norm_sf_plot.svg', format='svg', bbox_inches='tight', facecolor='white')
# ---------------------------------------------

# Показываем график на экране
plt.show()