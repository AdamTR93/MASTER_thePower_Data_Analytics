"""Configuración general del proyecto: rutas, colores y constantes."""

from pathlib import Path
import pandas as pd

# --- Rutas ---
RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
RUTA_DATOS_LIMPIOS = RAIZ_PROYECTO / 'data' / 'clean' / 'tmdb_movies_clean.csv'
RUTA_FIGURAS = RAIZ_PROYECTO / 'reports' / 'figures'

# --- Colores (inspirados en TMDB) ---
AZUL_OSCURO = '#0d253f'
AZUL_CLARO = '#01b4e4'
VERDE = '#90cea1'
GRIS = '#6b7280'

PALETA = [AZUL_OSCURO, AZUL_CLARO, VERDE, GRIS]

# --- Constantes del análisis ---
FECHA_CORTE = pd.Timestamp('2026-11-20')