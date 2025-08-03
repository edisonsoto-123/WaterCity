#!/usr/bin/env bash
# Script completo: captura clima, genera gráficas y reconstruye sitio web

# Cargar entorno de conda
source ~/miniconda3/etc/profile.d/conda.sh
conda activate base

# Ejecutar script de captura
python3 ~/YakutskWeather/get_weather.py

# Generar gráficas
python3 ~/YakutskWeather/graficas.py

# Copiar imágenes al sitio (content y public)
cp -v ~/YakutskWeather/images/*.png ~/YakutskWeather/weather-site/content/images/
cp -v ~/YakutskWeather/images/*.png ~/YakutskWeather/weather-site/public/images/

# Reconstruir el sitio
cd ~/YakutskWeather/weather-site
bash build.sh
