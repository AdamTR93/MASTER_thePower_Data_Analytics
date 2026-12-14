# 🎬 ¿Qué hace exitosa a una película?

Análisis exploratorio y dashboard interactivo de **71.810 películas** de The Movie Database (TMDB), estrenadas entre 1903 y 2023, combinadas con el **IPC de Estados Unidos** para entender qué factores se relacionan con el éxito de una película, tanto en valoración del público como en rendimiento en taquilla.

Proyecto final del Máster en Data Analytics de The Power Business School.

![Dashboard - Visión general](dashboard/capturas/vision_general.png)

## Preguntas del análisis

- ¿Una mayor inversión garantiza una mejor valoración del público?
- ¿Qué géneros son más rentables? ¿Es el terror el género con mayor retorno?
- ¿Influye el momento del año en la recaudación de una película?
- ¿Cómo ha evolucionado la duración de las películas a lo largo de las décadas?
- ¿Obtienen mejores resultados las películas de los grandes estudios de Hollywood?
- ¿Son hoy las películas más caras que antes una vez descontada la inflación?

## Principales conclusiones

- **La valoración y el éxito comercial siguen lógicas distintas.** El presupuesto apenas guarda relación con la nota del público (correlación de Spearman de -0,10), y los grandes estudios obtienen prácticamente la misma nota mediana que el resto de producciones (6,57 frente a 6,52, en las 17.748 películas con al menos 100 votos).
- **Los grandes estudios son una apuesta más segura.** Su ROI mediano es de 2,31 frente a 1,46, alrededor de un 60% más, y solo el 23,1% de sus películas no recupera su presupuesto en taquilla, frente al 40,0% del resto.
- **El terror es el género más rentable**, con un ROI mediano de 2,80 frente a 1,80 del resto de géneros, algo más de un 50% superior.
- **El momento del estreno importa.** Junio, julio y diciembre concentran las mayores recaudaciones y rentabilidades, mientras que septiembre y octubre son los meses menos favorables.
- **Las películas no se han vuelto más largas.** La duración mediana se mantiene entre 94 y 99 minutos desde 1960.
- **Las películas no son hoy más caras en términos reales.** Sin ajustar, el presupuesto crece con los años (Spearman rho = 0,22); ajustado con el IPC, la relación desaparece (rho = -0,09): la subida es casi toda inflación.
- **El éxito no está garantizado:** una de cada tres películas no recupera su presupuesto en taquilla.

📄 El informe completo, con el proceso, los resultados y las conclusiones, está en [docs/informe_tmdb.pdf](docs/informe_tmdb.pdf).

## Dataset

El proyecto combina dos fuentes, unidas por el año de estreno (`release_year` = año del IPC):

| Fuente | Descripción |
|---|---|
| [Full TMDB Movies Dataset 2024](https://www.kaggle.com/datasets/asaniczka/tmdb-movies-dataset-2023-930k-movies) | Más de 1,5 millones de registros de TMDB, publicados en Kaggle |
| [IPC de EE. UU. (CPIAUCNS)](https://fred.stlouisfed.org/series/CPIAUCNS) | Índice de precios al consumo anual desde 1913 (BLS, vía FRED), usado para expresar presupuestos y recaudaciones en dólares de 2023 |

El análisis reveló que los votos y la popularidad se actualizaron por última vez en septiembre de 2023, por lo que el periodo analizado es 1911–2023, con 2023 incompleto.

## Cómo ejecutar el proyecto

**Requisitos:** Python 3.11 o superior y Power BI Desktop (Windows) para el dashboard.

1. Clona el repositorio y crea el entorno virtual:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. **Análisis (`02_eda.ipynb`):** funciona directamente con el dataset limpio incluido en `data/clean/`.
3. **Limpieza (`01_limpieza.ipynb`), opcional:** descarga [Full TMDB Movies Dataset 2024](https://www.kaggle.com/datasets/asaniczka/tmdb-movies-dataset-2023-930k-movies) desde Kaggle, crea la carpeta `data/raw/` y guarda en ella `TMDB_movie_dataset_v11.csv`. No se incluye en el repositorio por superar los 100 MB. Si el dataset se ha actualizado en Kaggle, los resultados pueden variar ligeramente.
4. **Dashboard:** abre `dashboard/dashboard_cine.pbix` con Power BI Desktop. Los datos van incluidos en el archivo.

## Proceso

**1. Limpieza de datos** (`notebooks/01_limpieza.ipynb`)

Partiendo de 1.538.765 registros, se aplicó un proceso de limpieza en el que cada decisión se justificó con datos. El mínimo de 10 votos permite superar las 50.000 películas, y los análisis de la nota se limitan a las 17.748 con al menos 100 votos (variable `reliable_rating`):

| Paso | Películas |
|---|---|
| Dataset original | 1.538.765 |
| Solo películas estrenadas | 1.477.088 |
| Sin contenido para adultos | 1.326.180 |
| Con fecha de estreno | 1.006.407 |
| Fecha entre 1895 y la fecha de corte | 1.006.074 |
| Mínimo de 10 votos | 78.583 |
| Sin cortometrajes | 71.812 |
| Sin duplicados | 71.810 |

Además, se detectaron y trataron valores nulos ocultos como ceros, presupuestos erróneos, duplicados y sesgos del dataset, se unió el IPC para calcular los importes en dólares de 2023, y se crearon nuevas variables como el ROI, el género principal o la participación de un gran estudio. Para esta última se incluyeron también las filiales de cada estudio (como Marvel Studios, Lucasfilm o DreamWorks Animation), ya que TMDB registra el estudio que produce cada película y no su empresa matriz.

**2. Análisis exploratorio y estadístico** (`notebooks/02_eda.ipynb`)

Análisis univariante, bivariante y temporal, y contraste de seis hipótesis mediante pruebas no paramétricas (Spearman, Mann-Whitney y Kruskal-Wallis), teniendo en cuenta tanto la significación estadística como el tamaño del efecto.

**3. Dashboard interactivo** (`dashboard/dashboard_cine.pbix`)

Dashboard en Power BI de cuatro páginas, con un diseño inspirado en la web de TMDB y filtros por género, década, idioma y tipo de productora:

| Visión general | Rentabilidad |
|---|---|
| ![](dashboard/capturas/vision_general.png) | ![](dashboard/capturas/rentabilidad.png) |
| **Cine en términos reales** | **Top películas** |
| ![](dashboard/capturas/inflacion.png) | ![](dashboard/capturas/top_peliculas.png) |

## Herramientas

- **Python 3.11:** pandas, NumPy, Matplotlib, Seaborn y SciPy
- **Power BI Desktop:** Power Query, DAX y formato condicional
- **Visual Studio Code**, **Git** y **GitHub**

## Estructura del repositorio

```
proyecto_EDA_cine/
├── dashboard/
│   ├── capturas/                    # Capturas de las páginas del dashboard
│   ├── dashboard_cine.pbix          # Dashboard de Power BI
│   └── tema_tmdb.json               # Tema con los colores de TMDB
├── data/
│   ├── clean/
│   │   └── tmdb_movies_clean.csv    # Dataset limpio (71.810 películas)
│   ├── external/
│   │   └── cpi_usa.csv              # IPC anual de EE. UU. (segunda fuente)
│   └── raw/                         # Dataset original (no incluido en el repo, >100 MB)
├── docs/
│   └── informe_tmdb.pdf             # Informe explicativo del análisis
├── notebooks/
│   ├── 01_limpieza.ipynb            # Transformación y limpieza
│   └── 02_eda.ipynb                 # Análisis exploratorio y estadístico
├── reports/
│   └── figures/                     # Gráficos exportados desde el notebook
├── src/
│   ├── __init__.py                  # Convierte src en un paquete importable
│   ├── config.py                    # Rutas, colores y constantes
│   ├── estadistica.py               # Funciones de los tests estadísticos
│   └── visualizacion.py             # Estilo y funciones de los gráficos
├── .gitignore
├── README.md
└── requirements.txt
```

## Autor

**Adam Tomàs Romero** · [LinkedIn](https://www.linkedin.com/in/adamtomrom/) · [GitHub](https://github.com/AdamTR93)

*Datos: The Movie Database (TMDB). Este proyecto no está respaldado ni certificado por TMDB.*