# sea_level_predictor.py

# Importa as bibliotecas
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Lê os dados do arquivo CSV
    df = pd.read_csv('epa-sea-level.csv')

    # Cria o gráfico de dispersão
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Linha de melhor ajuste usando todos os anos (até 2050)
    res_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    x_all = np.arange(df['Year'].min(), 2051)  # anos de 1880 até 2050
    y_all = res_all.slope * x_all + res_all.intercept
    plt.plot(x_all, y_all)

    # Linha de melhor ajuste usando apenas os dados a partir de 2000 (até 2050)
    df_2000 = df[df['Year'] >= 2000]
    res_2000 = linregress(df_2000['Year'], df_2000['CSIRO Adjusted Sea Level'])
    x_2000 = np.arange(2000, 2051)
    y_2000 = res_2000.slope * x_2000 + res_2000.intercept
    plt.plot(x_2000, y_2000)

    # Título e rótulos
    plt.title('Rise in Sea Level')
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')

    # Salva o gráfico em arquivo .png
    plt.savefig('sea_level_plot.png')

    # Retorna o objeto do eixo
    return plt.gca()
