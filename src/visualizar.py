import pandas as pd
import matplotlib.pyplot as plt
import os

def generar_graficos():
    print("Generando Dashboard de Movilidad...")

    # GRÁFICO 1: RUTAS
    if os.path.exists("output/rutas_top"):
        df = pd.read_parquet("output/rutas_top").head(10).sort_values("total_viajes")
        df["ruta"] = df["zona_origen"] + " -> " + df["zona_destino"]
        
        plt.figure(figsize=(10, 6))
        plt.barh(df["ruta"], df["total_viajes"], color='skyblue')
        plt.title("Top 10 Rutas Frecuentes")
        plt.xlabel("Viajes")
        plt.tight_layout()
        plt.savefig("grafico_rutas.png")
        print("Generado: grafico_rutas.png")

    # GRÁFICO 2: HORAS PUNTA
    if os.path.exists("output/horas_punta"):
        df = pd.read_parquet("output/horas_punta").sort_values("hora_dia")
        
        plt.figure(figsize=(10, 6))
        plt.plot(df["hora_dia"], df["demanda_viajes"], marker='o', color='red')
        plt.title("Demanda por Hora (Optimización de Flota)")
        plt.xlabel("Hora del día")
        plt.grid(True, alpha=0.3)
        plt.xticks(range(0, 24))
        plt.tight_layout()
        plt.savefig("grafico_horas.png")
        print("Generado: grafico_horas.png")

    # GRÁFICO 3: RENTABILIDAD
    if os.path.exists("output/rentabilidad"):
        df = pd.read_parquet("output/rentabilidad").sort_values("rentabilidad_promedio", ascending=False)
        
        plt.figure(figsize=(10, 6))
        plt.bar(df["zona_origen"], df["rentabilidad_promedio"], color='green')
        plt.title("Rentabilidad (€/Km) por Zona")
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig("grafico_rentabilidad.png")
        print("Generado: grafico_rentabilidad.png")

if __name__ == "__main__":
    generar_graficos()