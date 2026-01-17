import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Configuración
NUM_REGISTROS = 1000000
OUTPUT_FILE = "taxis_granada_simulacion.csv"

# Zonas de Granada 
ZONAS = [
    "Centro - Catedral", "Albaicín", "Sacromonte", "Zaidín - PTS", 
    "Chana", "Norte - Cartuja", "Estación Autobuses", "Alhambra", 
    "Realejo", "Genil", "Aeropuerto GRX"
]

# Pesos de probabilidad (El centro y PTS tienen más tráfico)
PESOS_ZONAS = [0.2, 0.1, 0.05, 0.2, 0.1, 0.1, 0.1, 0.05, 0.05, 0.03, 0.02]

print(f"Generando {NUM_REGISTROS} viajes simulados en Granada...")

# 1. Generar Fechas
fecha_inicio = datetime(2025, 1, 1)
fechas = [fecha_inicio + timedelta(minutes=random.randint(0, 90*24*60)) for _ in range(NUM_REGISTROS)]

# 2. Generar Origen y Destino
origenes = np.random.choice(ZONAS, NUM_REGISTROS, p=PESOS_ZONAS)
destinos = np.random.choice(ZONAS, NUM_REGISTROS, p=PESOS_ZONAS)

# 3. Lógica de Negocio Simulada
# Si vas al Aeropuerto, es más caro y lejos
distancias = []
precios = []

for org, dest in zip(origenes, destinos):
    dist_base = random.uniform(1.5, 8.0) # Km dentro de ciudad
    precio_base = 5.0 + (dist_base * 1.2) # Bajada bandera + precio km
    
    if "Aeropuerto" in org or "Aeropuerto" in dest:
        dist_base += 15.0
        precio_base += 25.0
    
    if org == dest: # Viaje muy corto dentro del mismo barrio
        dist_base = random.uniform(0.5, 1.5)
        precio_base = 4.0
        
    distancias.append(round(dist_base, 2))
    precios.append(round(precio_base, 2))

# 4. Crear DataFrame
df = pd.DataFrame({
    'id_viaje': range(1, NUM_REGISTROS + 1),
    'fecha_hora': fechas,
    'zona_origen': origenes,
    'zona_destino': destinos,
    'distancia_km': distancias,
    'precio_eur': precios,
    'metodo_pago': np.random.choice(['Efectivo', 'Tarjeta', 'App'], NUM_REGISTROS)
})

# 5. Guardar CSV
df.to_csv(OUTPUT_FILE, index=False)
print(f"Archivo '{OUTPUT_FILE}' generado con {len(df)} filas.")