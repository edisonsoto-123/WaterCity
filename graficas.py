import matplotlib
matplotlib.use('Agg')  # Evita usar Qt en WSL

import pandas as pd
import matplotlib.pyplot as plt
import os

# Ruta absoluta del CSV
csv_path = "/home/edison/YakutskWeather/clima-yakutsk-hoy.csv"
df = pd.read_csv(csv_path, parse_dates=['datetime'])

# Si no hay datos, salir
if df.empty:
    print("❌ No hay datos en el CSV.")
    exit()

# Última fecha/hora registrada
last_time = df['datetime'].iloc[-1]

# Carpeta de salida
output_dir = "/home/edison/YakutskWeather/images"
os.makedirs(output_dir, exist_ok=True)

def save_graph(x, y, ylabel, title, filename, color):
    plt.figure(figsize=(9,4))
    plt.plot(x, y, color=color, marker='o', markersize=3, linewidth=1)
    plt.title(f"{title}\nÚltima actualización: {last_time}")
    plt.xlabel("Tiempo")
    plt.ylabel(ylabel)
    plt.xticks(rotation=45)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig(f"{output_dir}/{filename}")
    plt.close()

# Generar todas las gráficas
save_graph(df['datetime'], df['temp'], "°C", "Temperatura vs Tiempo en Yakutsk", "temperature.png", "red")
save_graph(df['datetime'], df['pressure'], "hPa", "Presión Atmosférica vs Tiempo en Yakutsk", "presion.png", "blue")
save_graph(df['datetime'], df['rain_1h'], "mm", "Lluvia vs Tiempo en Yakutsk", "lluvia.png", "green")
save_graph(df['datetime'], df['snow_1h'], "mm", "Nieve vs Tiempo en Yakutsk", "nieve.png", "cyan")
save_graph(df['datetime'], df['wind_speed'], "m/s", "Velocidad del Viento vs Tiempo en Yakutsk", "viento.png", "orange")

print(" Gráficas actualizadas correctamente.")
