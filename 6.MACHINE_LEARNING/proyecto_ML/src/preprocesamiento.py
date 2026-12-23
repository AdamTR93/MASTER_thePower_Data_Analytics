import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OrdinalEncoder, OneHotEncoder, StandardScaler


def preprocesar(X_train, X_test):
    """
    Preprocesa X_train y X_test del dataset de estudiantes.

    Todo lo que aprende (medianas, modas, categorías, medias y desviaciones)
    lo aprende solo con X_train, y después lo aplica a X_test.

    Devuelve X_train y X_test ya procesados, sin nulos, sin texto y con las
    variables numéricas escaladas.
    """
    # Copias para no modificar los DataFrames originales del notebook
    X_train = X_train.copy()
    X_test = X_test.copy()

    # Listas de columnas
    cols_num_nulos = ['horas_sueno']
    cols_cat_nulos = ['horario_estudio_preferido', 'estilo_aprendizaje']
    cols_onehot = ['horario_estudio_preferido', 'estilo_aprendizaje']
    num_cols = ['horas_estudio_semanal', 'nota_anterior', 'tasa_asistencia',
                'horas_sueno', 'edad']

    # 1. Nulos: mediana para la numérica y moda para las categóricas
    imput_num = SimpleImputer(strategy='median').set_output(transform='pandas')
    imput_cat = SimpleImputer(strategy='most_frequent').set_output(transform='pandas')

    X_train[cols_num_nulos] = imput_num.fit_transform(X_train[cols_num_nulos])
    X_test[cols_num_nulos] = imput_num.transform(X_test[cols_num_nulos])

    X_train[cols_cat_nulos] = imput_cat.fit_transform(X_train[cols_cat_nulos])
    X_test[cols_cat_nulos] = imput_cat.transform(X_test[cols_cat_nulos])

    # 2. Binaria: tiene_tutor a 0 y 1
    X_train['tiene_tutor'] = X_train['tiene_tutor'].map({'No': 0, 'Sí': 1})
    X_test['tiene_tutor'] = X_test['tiene_tutor'].map({'No': 0, 'Sí': 1})

    # 3. Con orden: nivel_dificultad a 0, 1 y 2
    codificador_ord = OrdinalEncoder(categories=[['Fácil', 'Medio', 'Difícil']]).set_output(transform='pandas')

    X_train[['nivel_dificultad']] = codificador_ord.fit_transform(X_train[['nivel_dificultad']])
    X_test[['nivel_dificultad']] = codificador_ord.transform(X_test[['nivel_dificultad']])

    # 4. Sin orden: one-hot de horario y estilo de aprendizaje
    codificador_oh = OneHotEncoder(drop='first', sparse_output=False, handle_unknown='ignore').set_output(transform='pandas')

    onehot_train = codificador_oh.fit_transform(X_train[cols_onehot])
    onehot_test = codificador_oh.transform(X_test[cols_onehot])

    X_train = pd.concat([X_train.drop(columns=cols_onehot), onehot_train], axis=1)
    X_test = pd.concat([X_test.drop(columns=cols_onehot), onehot_test], axis=1)

    # 5. Escalado de las numéricas originales
    escalador = StandardScaler().set_output(transform='pandas')

    X_train[num_cols] = escalador.fit_transform(X_train[num_cols])
    X_test[num_cols] = escalador.transform(X_test[num_cols])

    return X_train, X_test