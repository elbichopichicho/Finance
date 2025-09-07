import matplotlib.pyplot as plt

# Eje x: trimestres desde 2022 a 2025
trimestres = [f"Q{q} {y}" for y in range(2022, 2026) for q in range(1, 5)]

# Ingresos en billions USD
ingresos_nvda = [2.05, 2.37, 2.94, 3.26, 3.75, 3.81, 3.83, 3.62, 4.28, 10.3, 14.5, 18.4, 22.6, 26.3, 30.8, 35.6]
ingresos_amd = [2.8, 1.49, 1.61, 1.66, 1.3, 1.32, 1.6, 2.28, 2.34, 2.83, 3.55, 3.86, 3.67, 3.24, None, None]

# Gráfico
plt.figure(figsize=(14, 6))
bar_width = 0.35
pos = range(len(trimestres))

# Barras
bars_nvda = plt.bar([p - bar_width/2 for p in pos], ingresos_nvda, width=bar_width, color='blue', label='Nvidia')
bars_amd = plt.bar([p + bar_width/2 for p in pos], 
                   [v if v is not None else 0 for v in ingresos_amd], 
                   width=bar_width, color='red', label='AMD')

# Títulos y etiquetas
plt.xlabel('Trimestre')
plt.ylabel('Ingresos Data Center (billions USD)')
plt.title('Ingresos Trimestrales por Data Center - Nvidia vs AMD (2022-2025)')
plt.xticks(pos, trimestres, rotation=45)
plt.legend()
plt.grid(axis='y', linestyle=':', alpha=0.7)

# Mostrar valores sobre las barras
for bar in bars_nvda:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 0.2, f'{yval:.2f}', ha='center', va='bottom')

for bar, val in zip(bars_amd, ingresos_amd):
    if val is not None:
        plt.text(bar.get_x() + bar.get_width()/2, val + 0.2, f'{val:.2f}', ha='center', va='bottom')

plt.tight_layout()
plt.show()

###### Analisis y descripcion revenues data center NVDA vs AMD
# Comparativa de los ingresos por Data Center desde FY22 a FY25
# Por el lado de NVD, DC representa hoy casi el 90% de los ingresos de la compañia mejorando considerablente sus ingresos YoY
# En cambio por el lado de AMD es el 42%, si bien vemos un creciemiento sostenido y aun sin finalizar su FY25, la diferencia entre ambos es muy notoria sobre todo a partir del 2023
# El precio de la accion es bastante similar hoy, pero en la comparativa de este segmento NVDA lleva una amplia ventaja.
#
#   
