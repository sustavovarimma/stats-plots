from scipy.stats import geom
import matplotlib.pyplot as plt

plt.rcParams['font.family'] = 'DejaVu Sans'

fig, ax = plt.subplots(1, 1, figsize=(10, 6))

p_values = [0.1, 0.25, 0.5]
colors = ['b', 'g', 'r']
markers = ['o', 's', '^']

x = list(range(1, 15))

for p, color, marker in zip(p_values, colors, markers):
    pmf = geom.pmf(x, p)
    ax.plot(x, pmf, marker=marker, color=color, ms=8,
            linestyle='None', label=f'p = {p}')
    ax.vlines(x, 0, pmf, colors=color, lw=2, alpha=0.5)

ax.set_xlabel('k (номер испытания до первого успеха)')
ax.set_ylabel('P(X = k)')
ax.set_title('Функция вероятности геометрического распределения')
ax.set_xticks(x)
ax.grid(alpha=0.3, linestyle='--')
ax.legend(title='Параметр p')

plt.tight_layout()
plt.savefig('geom_distribution.png', dpi=300, bbox_inches='tight')
plt.show()