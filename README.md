# Pipeline de Análisis de Movilidad Urbana (Granada)
Este proyecto es una solución completa de **Ingeniería de Datos** para optimizar la flota de taxis en Granada mediante análisis de datos.

Ante la inexistencia de datos públicos abiertos **(Open Data)** sobre viajes de taxi en Granada, he desarrollado un módulo de **generación de datos sintéticos** basado en densidades poblacionales reales, sobre el cual se ejecuta un pipeline **ETL (Extract, Transform, Load)** utilizando **Apache Spark**.

# Arquitectura del Proyecto
El flujo de datos sigue una arquitectura ETL clásica optimizada para Big Data:

1. **Generación de Datos:** Script en Python que simula 1 millón de registros de viajes, aplicando lógica de negocio compleja (tarifas por zona, recargos de aeropuerto, horas punta).

2. **Procesamiento ETL:** Procesamiento distribuido con `PySpark` para limpiar datos, calcular KPIs y agregar métricas de negocio.

3. **Almacenamiento:** Los datos procesados se almacenan en formato **Parquet** particionado para optimizar futuras consultas.

4. **Informe:** Visualización de resultados clave (Rutas Top, Análisis de Demanda).

# KPIs Analizados
* **Demanda:** Detección de las rutas más solicitadas.
* **Optimización:** Análisis de horas punta para asignación de flota.
* **Rentabilidad:** Cálculo de ingresos por kilómetro según la zona.

# Stack Tecnológico
* **Lenguaje:** Python 3.10

* **Procesamiento Distribuido:** Apache Spark (PySpark)

* **Análisis Exploratorio:** Pandas & NumPy

* **Almacenamiento:** Parquet (Almacenamiento columnar)

* **Visualización:** Matplotlib

# Cómo ejecutar el proyecto
Sigue estos pasos para reproducir el análisis en un entorno local:

1. **Instalación de dependencias**

```bash
pip install -r requirements.txt
```
*(Nota: Requiere Java 8 o superior instalado para Spark)*

2. **Generación de Datos (Simulación)**
```bash
python3 src/generador_granada.py
```

3. **Ejecución del Pipeline ETL**
```bash
python3 src/analisis_taxis.py
```

4. **Visualización de Resultados**
```bash
python3 src/visualizar.py
```

# Resultados del Análisis
El sistema es capaz de responder preguntas de negocio como:

* **Rutas de mayor demanda:** Identificación de flujos principales (ej. Centro -> Zaidín).

* **Optimización de flota:** Detección de horas valle y horas punta por barrio.

* **Análisis de rentabilidad:** Cálculo de ticket medio por kilómetro.

# 

![Top 10 rutas frecuentes](grafico_rutas.png)
![Demanda por horas](grafico_horas.png)
![Rentabilidad (euros/Km) por Zona](grafico_rentabilidad.png)

# 
**Autor:** *José Andrés Valverde Baz*
# 