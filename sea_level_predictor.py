# sea_level_predictor.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # 1) Ler dados
    df = pd.read_csv('epa-sea-level.csv')  # o arquivo precisa estar na mesma pasta

    # 2) Scatter de todos os dados
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], s=10)

    # 3) Linha de melhor ajuste - TODOS os anos (estender até 2050)
    res_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    x_all = np.arange(df['Year'].min(), 2051)
    y_all = res_all.slope * x_all + res_all.intercept
    plt.plot(x_all, y_all, label='Best fit line (all years)')

    # 4) Linha de melhor ajuste - de 2000 em diante (estender até 2050)
    df_2000 = df[df['Year'] >= 2000]
    res_2000 = linregress(df_2000['Year'], df_2000['CSIRO Adjusted Sea Level'])
    x_2000 = np.arange(2000, 2051)
    y_2000 = res_2000.slope * x_2000 + res_2000.intercept
    plt.plot(x_2000, y_2000, label='Best fit line (2000-present)')

    # 5) Título e rótulos EXATOS que o FCC valida
    plt.title('Rise in Sea Level')
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.legend(loc='best')

    # 6) Salvar e retornar eixo/figura conforme o FCC espera
    plt.savefig('sea_level_plot.png')
    return plt.gca()