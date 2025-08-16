# %%

import pandas as pd
import matplotlib.pyplot as plt

# %%

df = pd.read_excel('./conceito_enade_2023.xlsx')

df = df.drop_duplicates()

df.loc[:, :'Ano'] = df.loc[:, :'Ano'].fillna(0)

df = df.loc[:9812]

df['Ano'] = df['Ano'].astype(int)

df = df[df['Ano'] >= 2020]



df.head()
# %%

## universidade

universidades = df[['Código da IES', 'Nome da IES*', 'Sigla da IES*', 'Categoria Administrativa']]

# universidades = universidades.drop_duplicates(subset='Código da IES')

universidades = universidades.sort_values('Nome da IES*').reset_index().drop(columns='index')

universidades


# %%

## cursos

cursos = df[['Código do Curso', 'Área de Avaliação', 'Grau Acadêmico']]

# cursos.drop_duplicates(subset='Área de Avaliação', inplace=True)

cursos = cursos.sort_values('Área de Avaliação').reset_index().drop(columns='index')

cursos
# %%

## universidade_curso

universidade_curso = pd.concat([cursos['Código do Curso'], universidades['Código da IES']], axis=1)

universidade_curso