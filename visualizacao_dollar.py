"""
Projeto Visualização da Informação
Dataset: USD_BRL_hist.csv - Cotação histórica do dólar (USD) em Reais (BRL)
         Período: 2010 a 2019

Três visualizações de unidades diferentes:
  Plot 1 – Visualização Temporal: Série temporal completa (2010–2019)
  Plot 2 – Estatística Descritiva: Média anual do câmbio (gráfico de barras)
  Plot 3 – Estatística Descritiva: Distribuição das cotações (histograma)
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np

# ─────────────────────────────────────────────
# LEITURA E PREPARAÇÃO DO DATASET
# ─────────────────────────────────────────────
df = pd.read_csv('USD_BRL_hist.csv')
df.columns = ['Data', 'USD_BRL']
df['Data'] = pd.to_datetime(df['Data'], format='%d.%m.%Y')
df = df.sort_values('Data').reset_index(drop=True)
df['Ano'] = df['Data'].dt.year

# Média anual
media_anual = df.groupby('Ano')['USD_BRL'].mean()


# ─────────────────────────────────────────────
# PLOT 1 – VISUALIZAÇÃO TEMPORAL
# Série temporal completa 2010–2019
# ─────────────────────────────────────────────
fig1, ax1 = plt.subplots(figsize=(12, 5))

ax1.plot(df['Data'], df['USD_BRL'], color='#2B7BB9', linewidth=1.2,
         label='Cotação diária')

# Linha de média geral
media_geral = df['USD_BRL'].mean()
ax1.axhline(media_geral, color='#E07B39', linewidth=1.5,
            linestyle='--', label=f'Média geral: R$ {media_geral:.2f}')

# Anotação do pico máximo
idx_max = df['USD_BRL'].idxmax()
ax1.annotate(f'Máx: R$ {df.loc[idx_max,"USD_BRL"]:.2f}\n'
             f'({df.loc[idx_max,"Data"].strftime("%d/%m/%Y")})',
             xy=(df.loc[idx_max, 'Data'], df.loc[idx_max, 'USD_BRL']),
             xytext=(20, -30), textcoords='offset points',
             arrowprops=dict(arrowstyle='->', color='gray'),
             fontsize=8, color='#333333')

ax1.set_title('Cotação Histórica USD/BRL – 2010 a 2019', fontsize=14, pad=12)
ax1.set_xlabel('Data')
ax1.set_ylabel('R$ por 1 USD')
ax1.legend(framealpha=0.9)
ax1.grid(axis='y', linestyle='--', alpha=0.4)
ax1.yaxis.set_major_formatter(ticker.FormatStrFormatter('R$ %.2f'))

plt.tight_layout()
fig1.savefig('plot1_serie_temporal.png', dpi=150)
plt.show()
plt.close(fig1)
print("Plot 1 salvo: plot1_serie_temporal.png")


# ─────────────────────────────────────────────
# PLOT 2 – ESTATÍSTICA DESCRITIVA
# Gráfico de barras: Média anual do USD/BRL
# ─────────────────────────────────────────────
fig2, ax2 = plt.subplots(figsize=(10, 5))

anos = media_anual.index.astype(str)
valores = media_anual.values

# Paleta de cores graduada: azul claro → vermelho (baixo → alto)
norm = plt.Normalize(valores.min(), valores.max())
cores = plt.cm.RdYlBu_r(norm(valores))

bars = ax2.bar(anos, valores, color=cores, edgecolor='white', linewidth=0.8)

# Rótulo de valor em cada barra
for bar, val in zip(bars, valores):
    ax2.text(bar.get_x() + bar.get_width() / 2,
             bar.get_height() + 0.03,
             f'R$ {val:.2f}', ha='center', va='bottom', fontsize=9)

ax2.set_title('Média Anual da Cotação USD/BRL – 2010 a 2019', fontsize=14, pad=12)
ax2.set_xlabel('Ano')
ax2.set_ylabel('Média (R$ por 1 USD)')
ax2.set_ylim(0, valores.max() * 1.15)
ax2.yaxis.set_major_formatter(ticker.FormatStrFormatter('R$ %.2f'))
ax2.grid(axis='y', linestyle='--', alpha=0.4)

# Barra de cores como legenda contínua
sm = plt.cm.ScalarMappable(cmap='RdYlBu_r', norm=norm)
sm.set_array([])
cbar = fig2.colorbar(sm, ax=ax2, pad=0.02, shrink=0.8)
cbar.set_label('Nível do câmbio (R$)')

plt.tight_layout()
fig2.savefig('plot2_media_anual.png', dpi=150)
plt.show()
plt.close(fig2)
print("Plot 2 salvo: plot2_media_anual.png")


# ─────────────────────────────────────────────
# PLOT 3 – ESTATÍSTICA DESCRITIVA
# Histograma: distribuição de frequência das cotações
# ─────────────────────────────────────────────
fig3, ax3 = plt.subplots(figsize=(10, 5))

n, bins, patches = ax3.hist(df['USD_BRL'], bins=40,
                            color='#2B7BB9', edgecolor='white',
                            linewidth=0.6, alpha=0.85)

# Colorir cada barra pelo valor de câmbio
norm2 = plt.Normalize(bins.min(), bins.max())
for patch, left_edge in zip(patches, bins[:-1]):
    patch.set_facecolor(plt.cm.YlOrRd(norm2(left_edge)))

# Linhas de percentil
p25 = np.percentile(df['USD_BRL'], 25)
p50 = np.percentile(df['USD_BRL'], 50)
p75 = np.percentile(df['USD_BRL'], 75)

for val, label, cor in [(p25, '25%', '#1a7abf'),
                         (p50, 'Mediana', '#e05c00'),
                         (p75, '75%', '#8c1a00')]:
    ax3.axvline(val, color=cor, linewidth=1.8, linestyle='--')
    ax3.text(val + 0.02, ax3.get_ylim()[1] * 0.95,
             f'{label}\nR${val:.2f}', color=cor, fontsize=8,
             va='top')

ax3.set_title('Distribuição de Frequência das Cotações USD/BRL – 2010 a 2019',
              fontsize=14, pad=12)
ax3.set_xlabel('Cotação (R$ por 1 USD)')
ax3.set_ylabel('Frequência (nº de dias)')
ax3.xaxis.set_major_formatter(ticker.FormatStrFormatter('R$ %.2f'))
ax3.grid(axis='y', linestyle='--', alpha=0.4)

plt.tight_layout()
fig3.savefig('plot3_histograma.png', dpi=150)
plt.show()
plt.close(fig3)
print("Plot 3 salvo: plot3_histograma.png")

print("\nTodos os gráficos gerados com sucesso!")