"""Funciones de estilo y utilidades para los gráficos del proyecto."""

import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter

from src.config import AZUL_OSCURO,AZUL_CLARO, GRIS, PALETA, RUTA_FIGURAS


def aplicar_estilo():
    """Aplica el estilo visual del proyecto a todos los gráficos."""
    sns.set_theme(style='white', palette=PALETA)
    plt.rcParams.update({
        'figure.figsize': (10, 5),
        'axes.titlesize': 14,
        'axes.titleweight': 'bold',
        'axes.titlecolor': AZUL_OSCURO,
        'axes.labelcolor': GRIS,
        'xtick.color': GRIS,
        'ytick.color': GRIS,
        'axes.spines.top': False,
        'axes.spines.right': False,
    })


def guardar_figura(fig, nombre):
    """Guarda una figura en PNG en la carpeta reports/figures."""
    RUTA_FIGURAS.mkdir(parents=True, exist_ok=True)
    fig.savefig(RUTA_FIGURAS / f'{nombre}.png', dpi=150, bbox_inches='tight')


def histograma_con_mediana(df, columna, titulo, etiqueta_x, nombre_archivo, bins=30, binwidth=None, 
                           escala_log=False, decimales=2, formato_mediana = None):
    
    """Histograma de una variable numérica con una línea en su mediana."""
    
    fig, ax = plt.subplots()

    sns.histplot(data=df, x=columna, bins=bins, binwidth=binwidth, log_scale=escala_log,
                 color=AZUL_OSCURO, alpha=1, edgecolor='white', ax=ax)

    mediana = df[columna].median()
    if formato_mediana:
        texto_mediana = formato_mediana(mediana, None)
    else:
        texto_mediana = f'{mediana:,.{decimales}f}'
    ax.axvline(mediana, color=AZUL_CLARO, linestyle='--', linewidth=2, label=f'Mediana: {texto_mediana}')

    ax.set_title(titulo)
    ax.set_xlabel(etiqueta_x)
    ax.set_ylabel('Número de películas')
    ax.legend()

    guardar_figura(fig, nombre_archivo)
    return fig, ax

def formato_dinero(valor, posicion):
    """Formatea cantidades en dólares como '10 mil' o '25 M'."""
    if valor >= 1_000_000:
        return f'{valor / 1_000_000:,.0f} M'
    return f'{valor / 1_000:,.0f} mil'

def formato_roi(valor, posicion):
    """Formatea valores de ROI como '0,1x', '1x' o '10x'."""
    return f'{valor:g}x'.replace('.', ',')

def barras_horizontales(serie, titulo, etiqueta_x,nombre_archivo,formato_etiqueta = '%g'):
    """Gráfico de barras horizontales a partir de una Serie de conteos."""
  
    fig, ax = plt.subplots()

    sns.barplot(x = serie.values, y= serie.index.astype(str), orient= 'h',color= AZUL_OSCURO, ax = ax)
    ax.bar_label(ax.containers[0],padding=3, color=GRIS,fontsize=9,fmt=formato_etiqueta)
    ax.margins(x=0.1)

    ax.set_title(titulo)
    ax.set_xlabel(etiqueta_x)
    ax.set_ylabel('')
   
    guardar_figura(fig,nombre_archivo)
    return fig,ax