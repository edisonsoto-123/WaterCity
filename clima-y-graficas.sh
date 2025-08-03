#!/bin/bash
# Script completo para recolectar datos, graficar y actualizar sitio web

cd /home/edison/YakutskWeather

# Activar el entorno de conda
source ~/miniconda3/etc/profile.d/conda.sh
conda activate base

# Ejecutar el script de recolección
python get_weather.py

# Ejecutar el script de gráficas
python graficas.py

# Copiar imágenes generadas al sitio web
cp images/*.png weather-site/content/images/

# Regenerar el sitio web desde build.sh
cd weather-site
bash build.sh
