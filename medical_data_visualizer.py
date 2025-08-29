import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df = pd.read_csv('medical_examination.csv')

# 2
bmi = df['weight']/(((df['height'])/100)**2)

# .astype converte para um tipo de dado diferente
df['overweight'] = (bmi > 25).astype(int)

# 3
df['cholesterol'] = (df['cholesterol'] != 1).astype(int)

df['gluc'] = (df['gluc'] != 1).astype(int)

# 4
def draw_cat_plot():
    # 5
    df_cat = pd.melt(df, ['cholesterol', 'gluc', 'smoke', 'active', 'overweight', 'alco'])

    # 6
    df_cat = pd.melt(df, id_vars=['cardio'], value_vars=['cholesterol', 'gluc', 'smoke', 'active', 'overweight', 'alco'])
    
    # 7

    # define o catplot (gráfico de barras agrupado)
    fig = sns.catplot(
    # de onde os dados serão retirados
    data=df_cat,
    # conta a quantidade de ocorrências
    kind="count",
    # eixo x
    x="variable",
    # as barras são separadas por valor
    hue="value",
    # separa por cardio = 0 e cardio = 1
    col="cardio",
    # ordem no eixo x
    order=['active', 'alco', 'cholesterol', 'gluc', 'overweight', 'smoke']
    )

    fig.set_axis_labels('variable', 'total')

    # 8
    # 9
    fig.fig.savefig('catplot.png')
    return fig.fig


# 10
def draw_heat_map():
    # 11
    df_heat = df[
    (df['ap_lo'] <= df['ap_hi']) &
    (df['height'] >= df['height'].quantile(0.025)) &
    (df['height'] <= df['height'].quantile(0.975)) &
    (df['weight'] >= df['weight'].quantile(0.025)) &
    (df['weight'] <= df['weight'].quantile(0.975))
    ]

    # 12
    corr = df_heat.corr()

    # 13
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # 14
    fig, ax = plt.subplots(figsize=(11, 9))

    # 15
    sns.heatmap(
    corr,                # matriz de correlação
    mask=mask,           # máscara para metade superior
    annot=True,          # mostra os valores nas células
    fmt=".1f",           # formato dos números
    center=0,            # centraliza o gradiente de cor no zero
    vmax=0.3,            # valor máximo para a cor
    square=True,         # células quadradas
    linewidths=0.5,      # linhas entre células
    cbar_kws={"shrink": .5},  # barra de cor menor
    ax=ax
    )


    # 16
    fig.savefig('heatmap.png')
    return fig
