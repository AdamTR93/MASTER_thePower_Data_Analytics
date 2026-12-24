# Predicción del rendimiento académico de estudiantes
 
Proyecto del módulo de Machine Learning del Master in Data Analytics de The Power Business School. A partir de los hábitos y las características de 1000 estudiantes, se construyen dos modelos:
 
- **Regresión lineal**, para predecir la nota final del alumno (`nota_final`).
- **Regresión logística**, para predecir si el alumno aprueba o suspende (`aprobado`).
 
El objetivo práctico es entender qué factores se relacionan con el rendimiento académico y detectar a tiempo a los alumnos en riesgo de suspender, para poder ofrecerles ayuda.
 
## Índice
 
1. [Datos](#datos)
2. [Estructura del repositorio](#estructura-del-repositorio)
3. [Análisis exploratorio](#análisis-exploratorio)
4. [Preprocesamiento](#preprocesamiento)
5. [Modelo de regresión](#modelo-de-regresión)
6. [Modelo de clasificación](#modelo-de-clasificación)
7. [Conclusiones](#conclusiones)
8. [Limitaciones y siguientes pasos](#limitaciones-y-siguientes-pasos)
9. [Cómo ejecutar el proyecto](#cómo-ejecutar-el-proyecto)
 
## Datos
 
El dataset (`dataset_estudiantes.csv`) tiene 1000 alumnos y 11 variables:
 
| Variable | Tipo | Descripción |
| --- | --- | --- |
| `horas_estudio_semanal` | Numérica | Horas de estudio a la semana |
| `nota_anterior` | Numérica | Nota de la convocatoria anterior (0-100) |
| `tasa_asistencia` | Numérica | Porcentaje de asistencia a clase |
| `horas_sueno` | Numérica | Horas de sueño al día |
| `edad` | Numérica | Edad del alumno (18-29) |
| `nivel_dificultad` | Categórica ordinal | Dificultad de la asignatura: Fácil, Medio o Difícil |
| `tiene_tutor` | Categórica binaria | Si el alumno tiene tutor: Sí o No |
| `horario_estudio_preferido` | Categórica | Mañana, Tarde o Noche |
| `estilo_aprendizaje` | Categórica | Visual, Auditivo, Kinestésico o Lectura/Escritura |
| `nota_final` | Numérica | Nota final (0-100). **Variable objetivo de la regresión** |
| `aprobado` | Binaria | 1 si aprueba y 0 si suspende. **Variable objetivo de la clasificación** |
 
## Estructura del repositorio
 
```
proyecto_ML/
├── data/
│   └── raw/
│       └── dataset_estudiantes.csv
├── images/                   # Gráficos del README
├── notebooks/
│   ├── 01_EDA.ipynb            # Análisis exploratorio
│   └── 02_modelos.ipynb        # Preprocesamiento, regresión y clasificación
├── src/
│   └── preprocesamiento.py     # Función de preprocesamiento reutilizable
├── requirements.txt
└── README.md
```
 
## Análisis exploratorio
 
Los principales hallazgos del análisis exploratorio (`01_EDA.ipynb`) son:
 
- **Calidad de los datos.** No hay filas duplicadas ni valores incoherentes. Tres variables tienen nulos: `horas_sueno` (15 %), `horario_estudio_preferido` (10 %) y `estilo_aprendizaje` (5 %). Los valores atípicos son pocos y todos son posibles, así que se mantienen.
- **Variables más relacionadas con la nota final.** Las horas de estudio semanales (correlación de 0,51), la nota anterior (0,47) y la tasa de asistencia (0,32). Las horas de sueño y la edad prácticamente no se relacionan con ella. Entre las categóricas, tener tutor es la que marca más diferencias.
- **Fuga de datos.** La variable `aprobado` vale 1 exactamente cuando `nota_final` es 60 o más. Como una se calcula a partir de la otra, nunca se usan juntas: en la regresión se elimina `aprobado`, y en la clasificación, `nota_final`.
- **Clases desequilibradas.** El 89,8 % de los alumnos aprueba y solo el 10,2 % suspende. Esto condiciona el modelo de clasificación y la forma de evaluarlo.
 
## Preprocesamiento
 
Los datos se separan primero en entrenamiento (80 %) y test (20 %). Todas las transformaciones aprenden solo con los datos de entrenamiento y después se aplican a los de test, para evitar la fuga de datos. En la clasificación, la separación se hace con `stratify` para mantener la misma proporción de aprobados en los dos conjuntos.
 
| Paso | Variables | Técnica | Motivo |
| --- | --- | --- | --- |
| Nulos | `horas_sueno` | Mediana | Distribución en forma de campana y sin valores atípicos |
| Nulos | `horario_estudio_preferido`, `estilo_aprendizaje` | Moda | Pocos nulos y variables con poca influencia en la nota |
| Codificación | `tiene_tutor` | 0 y 1 | Variable binaria |
| Codificación | `nivel_dificultad` | `OrdinalEncoder` | Tiene un orden natural: Fácil < Medio < Difícil |
| Codificación | `horario_estudio_preferido`, `estilo_aprendizaje` | `OneHotEncoder` (`drop='first'`) | Sin orden entre categorías |
| Escalado | Las 5 numéricas | `StandardScaler` | Coeficientes comparables y regularización de la regresión logística |
 
El preprocesamiento está recogido en la función `preprocesar` de `src/preprocesamiento.py`, que se reutiliza en los dos modelos.
 
## Modelo de regresión
 
**Modelo:** regresión lineal (`LinearRegression`) para predecir la nota final.
 
| Conjunto | R² | MAE | RMSE |
| --- | --- | --- | --- |
| Entrenamiento | 0,39 | 6,03 | 7,56 |
| Test | 0,36 | 5,82 | 7,23 |
 
- El modelo explica el **36 %** de las diferencias de nota final y se equivoca de media en unos **5,8 puntos**.
- Los resultados en entrenamiento y test son muy parecidos, así que **no hay sobreajuste**.
- Los residuos se reparten al azar alrededor de 0, lo que indica que una relación lineal es adecuada. El modelo tiende a predecir valores cercanos a la media: sobrestima las notas más bajas y subestima las más altas.
 
![Notas reales frente a predichas](images/reales_vs_predichos.png)
 
**Variables más influyentes** (coeficientes con las numéricas escaladas):
 
| Variable | Coeficiente | Lectura |
| --- | --- | --- |
| `horas_estudio_semanal` | +3,42 | Unas 5 horas más de estudio a la semana suman unos 3,4 puntos |
| `nota_anterior` | +2,52 | Unos 15 puntos más en la nota anterior suman unos 2,5 puntos |
| `tasa_asistencia` | +1,71 | Unos 18 puntos más de asistencia suman unos 1,7 puntos |
| `nivel_dificultad` | −1,53 | Cada nivel más de dificultad resta 1,5 puntos |
| `tiene_tutor` | +0,68 | A igualdad del resto de variables, apenas influye |
 
![Coeficientes del modelo de regresión lineal](images/coeficientes.png)
 
Un hallazgo interesante: en el análisis exploratorio, tener tutor parecía muy relevante, pero en el modelo apenas pesa. Los alumnos con tutor estudian de media 13,6 horas semanales, frente a 7,7 de los que no tienen tutor. Al tener en cuenta todas las variables a la vez, el modelo atribuye la diferencia de nota a las horas de estudio.
 
## Modelo de clasificación
 
**Modelo:** regresión logística (`LogisticRegression`) para predecir si el alumno aprueba. La métrica clave es el **recall de los suspensos**: qué parte de los alumnos que suspenden detecta el modelo. El test tiene 200 alumnos, de los que 20 suspenden.
 
Se comparan tres enfoques:
 
| Enfoque | Accuracy | Suspensos detectados (de 20) | Recall suspensos | Precision suspensos | F1 suspensos |
| --- | --- | --- | --- | --- | --- |
| Sin ajustar (umbral 0,5) | 0,92 | 3 | 0,15 | 1,00 | 0,26 |
| `class_weight='balanced'` | 0,70 | 13 | 0,65 | 0,20 | 0,31 |
| Sin ajustar, umbral 0,7 | — | 8 | 0,40 | 0,42 | 0,41 |
| Sin ajustar, umbral 0,9 | — | 15 | 0,75 | 0,22 | 0,34 |
 
![Matrices de confusión](images/matrices_confusion.png)
 
- **El accuracy engaña.** El modelo sin ajustar acierta el 92 %, pero solo detecta 3 de los 20 suspensos. Un modelo que dijera siempre "aprueba" ya acertaría el 90 %.
- **`class_weight='balanced'`** hace que el modelo dé más importancia a los suspensos y detecta 13 de 20, a cambio de más falsas alarmas.
- **Ajustar el umbral de decisión** da los mejores resultados. Con un umbral de 0,9, el modelo detecta 15 de los 20 suspensos, señalando a un número de alumnos parecido al del modelo equilibrado (68 frente a 65). Con un umbral de 0,7 se consigue el mejor equilibrio entre recall y precision (F1 de 0,41).
- Los resultados en entrenamiento y test son parecidos, sin un sobreajuste preocupante.
 
## Conclusiones
 
- Las **horas de estudio**, la **nota anterior** y la **asistencia** son los factores que más se relacionan con el rendimiento académico. La dificultad de la asignatura lo reduce. Las horas de sueño, la edad, el horario de estudio y el estilo de aprendizaje apenas influyen.
- El efecto de **tener tutor** se explica en gran parte porque los alumnos con tutor estudian más horas.
- El modelo de regresión predice la nota final con un error medio de unos 6 puntos.
- Para detectar a los alumnos en riesgo, se recomienda la **regresión logística con un umbral de 0,9**: detecta 3 de cada 4 suspensos. Como ofrecer ayuda a un alumno que habría aprobado igualmente tiene poco coste, se prioriza no dejar escapar a los alumnos en riesgo.
 
## Limitaciones y siguientes pasos
 
**Limitaciones:**
 
- Las variables disponibles explican solo una parte de la nota final. Es probable que influyan otros factores que no están en el dataset, como la motivación o la situación personal.
- El test solo tiene 20 suspensos, por lo que las métricas de esta clase dependen mucho de qué alumnos hayan quedado en ese conjunto.
- El umbral de decisión se ha elegido comparando resultados en test, lo que puede hacer que las cifras sean algo optimistas.
 
**Siguientes pasos:**
 
- Elegir el umbral con validación cruzada sobre los datos de entrenamiento.
- Probar modelos que capten relaciones no lineales, como Random Forest o Gradient Boosting.
- Recoger el preprocesamiento y el modelo en un `Pipeline` de scikit-learn, entrenarlo con todos los datos y guardarlo con `joblib` para predecir alumnos nuevos.
 
## Cómo ejecutar el proyecto
 
1. Clona el repositorio y entra en la carpeta del proyecto.
2. Crea y activa un entorno virtual:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```
3. Instala las dependencias:
   ```
   pip install -r requirements.txt
   ```
4. Ejecuta los notebooks en orden: primero `notebooks/01_EDA.ipynb` y después `notebooks/02_modelos.ipynb`.
 
**Tecnologías:** Python 3.11, pandas, NumPy, Matplotlib, seaborn y scikit-learn.
 
## Autor
 
**Adam** · [GitHub](https://github.com/AdamTR93) · [LinkedIn](https://www.linkedin.com/in/adamtomrom/)
 
