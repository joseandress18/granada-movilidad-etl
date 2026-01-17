import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, hour, count, avg, desc
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType, TimestampType

def iniciar_spark():
    return SparkSession.builder \
        .appName("Granada_Taxi_ETL") \
        .master("local[*]") \
        .getOrCreate()

def obtener_esquema_granada():
    return StructType([
        StructField("id_viaje", IntegerType(), True),
        StructField("fecha_hora", TimestampType(), True),
        StructField("zona_origen", StringType(), True),
        StructField("zona_destino", StringType(), True),
        StructField("distancia_km", DoubleType(), True),
        StructField("precio_eur", DoubleType(), True),
        StructField("metodo_pago", StringType(), True)
    ])

def main():
    spark = iniciar_spark()
    
    # 1. EXTRACT
    print("Leyendo datos de movilidad Granada...")
    schema = obtener_esquema_granada()
    df = spark.read.csv("taxis_granada_simulacion.csv", header=True, schema=schema)

    # 2. TRANSFORM
    print("Ejecutando lógica de negocio...")

    # KPI 1: Rutas más frecuentes
    rutas_populares = df.groupBy("zona_origen", "zona_destino") \
        .agg(count("*").alias("total_viajes")) \
        .orderBy(desc("total_viajes"))

    # KPI 2: Horas Punta (Optimización de Flota)
    df_con_hora = df.withColumn("hora_dia", hour(col("fecha_hora")))
    horas_punta = df_con_hora.groupBy("hora_dia") \
        .agg(count("*").alias("demanda_viajes")) \
        .orderBy("hora_dia")

    # KPI 3: Rentabilidad por Zona (Euros/Km)
    rentabilidad = df.withColumn("eur_por_km", col("precio_eur") / col("distancia_km")) \
        .groupBy("zona_origen") \
        .agg(avg("eur_por_km").alias("rentabilidad_promedio")) \
        .orderBy(desc("rentabilidad_promedio"))

    # 3. LOAD (Guardamos todo para el Dashboard)
    print("Guardando datos procesados...")
    rutas_populares.write.mode("overwrite").parquet("output/rutas_top")
    horas_punta.write.mode("overwrite").parquet("output/horas_punta")
    rentabilidad.write.mode("overwrite").parquet("output/rentabilidad")
    
    print("¡ETL Finalizado! Datos listos en carpeta 'output/'")
    spark.stop()

if __name__ == "__main__":
    main()