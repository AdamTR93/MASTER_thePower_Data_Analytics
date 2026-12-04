"""Funciones para los contrastes de hipótesis del proyecto."""

from scipy import stats

ALPHA = 0.05


def test_spearman(df, columna_x, columna_y):
    """Correlación de Spearman entre dos variables numéricas, con su interpretación."""
    datos = df[[columna_x, columna_y]].dropna()
    rho, p_valor = stats.spearmanr(datos[columna_x], datos[columna_y])

    print(f'Correlación de Spearman entre {columna_x} y {columna_y}')
    print(f'Películas analizadas: {len(datos):,}')
    print(f'rho = {rho:.3f} | p-valor = {p_valor:.4g}')

    if p_valor < ALPHA:
        print('Resultado: se rechaza H0, la correlación es estadísticamente significativa.')
    else:
        print('Resultado: no se rechaza H0, no hay evidencia de correlación.')

    fuerza = abs(rho)
    if fuerza < 0.1:
        print(f'Fuerza de la relación: despreciable (|rho| = {fuerza:.3f}, menor que 0,1)')
    elif fuerza < 0.3:
        print(f'Fuerza de la relación: débil (|rho| = {fuerza:.3f}, entre 0,1 y 0,3)')
    elif fuerza < 0.5:
        print(f'Fuerza de la relación: moderada (|rho| = {fuerza:.3f}, entre 0,3 y 0,5)')
    else:
        print(f'Fuerza de la relación: fuerte (|rho| = {fuerza:.3f}, mayor que 0,5)')

    return rho, p_valor


def test_kruskal(df, columna_grupo, columna_valor):
    """Prueba de Kruskal-Wallis para comparar una variable numérica entre tres o más grupos."""
    datos = df[[columna_grupo, columna_valor]].dropna()
    grupos = [grupo[columna_valor] for _, grupo in datos.groupby(columna_grupo)]
    estadistico, p_valor = stats.kruskal(*grupos)

    print(f'Kruskal-Wallis: {columna_valor} según {columna_grupo}')
    print(f'Películas analizadas: {len(datos):,} | Grupos comparados: {len(grupos)}')
    print(f'H = {estadistico:.2f} | p-valor = {p_valor:.4g}')

    if p_valor < ALPHA:
        print('Resultado: se rechaza H0, existen diferencias significativas entre grupos.')
    else:
        print('Resultado: no se rechaza H0, no hay evidencia de diferencias entre grupos.')

    epsilon2 = estadistico / (len(datos) - 1)
    print(f'Tamaño del efecto (ε²): {epsilon2:.3f}')

    return estadistico, p_valor


def test_mann_whitney(grupo_1, grupo_2, nombre_1, nombre_2):
    """Prueba de Mann-Whitney para comparar una variable numérica entre dos grupos."""
    grupo_1 = grupo_1.dropna()
    grupo_2 = grupo_2.dropna()
    estadistico, p_valor = stats.mannwhitneyu(grupo_1, grupo_2)

    print(f'Mann-Whitney: {nombre_1} frente a {nombre_2}')
    print(f'{nombre_1}: {len(grupo_1):,} películas | mediana = {grupo_1.median():.2f}')
    print(f'{nombre_2}: {len(grupo_2):,} películas | mediana = {grupo_2.median():.2f}')
    print(f'p-valor = {p_valor:.4g}')

    if p_valor < ALPHA:
        print('Resultado: se rechaza H0, existen diferencias significativas entre los dos grupos.')
    else:
        print('Resultado: no se rechaza H0, no hay evidencia de diferencias entre los dos grupos.')

    return estadistico, p_valor