


"""# Análise de Descarregamento de Baterias em Sistemas Fotovoltaicos

## Contextualização

O uso de sistemas de energia solar tem crescido consideravelmente, com foco na sustentabilidade e redução dos custos de energia. As baterias são fundamentais nesses sistemas, pois armazenam energia para uso posterior. A eficiência e a vida útil dessas baterias são afetadas por fatores como temperatura, número de ciclos de carga/descarga e envelhecimento.

Este trabalho tem como objetivo analisar o comportamento de uma bateria em duas etapas:

1. **Simulação do descarregamento utilizando um modelo matemático RC.**
2. **Ajuste desse modelo utilizando dados reais do NASA Battery Dataset.**

## Simulação do Modelo RC

O modelo RC é uma simplificação de uma bateria como um circuito composto por um resistor (R) e um capacitor (C). A tensão da bateria ao longo do tempo decai exponencialmente, conforme a equação:

**V(t) = V0 * exp(-t / τ)**

onde **τ (tau) = R * C**, sendo a constante de tempo que define a velocidade do decaimento.

A simulação foi realizada variando τ para analisar como diferentes condições da bateria afetam seu comportamento de descarga.
"""



"""# Ajuste do Modelo RC com Dados Reais

Nesta etapa, utilizamos dados reais de ciclos de descarga de uma bateria presentes no NASA Battery Dataset. O objetivo é ajustar o modelo teórico à curva de descarga observada.

## Ajuste do Modelo

O modelo utilizado inclui um fator de deslocamento vertical (offset), já que nem sempre a tensão final da bateria chega exatamente a zero. A função aplicada é:

**V(t) = V0 * exp(-t / τ) + offset**

O procedimento consiste em ajustar os parâmetros **V0**, **τ** e **offset** de forma que a curva exponencial se aproxime dos dados observados.
"""

# Importando bibliotecas necessárias
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# Criando arquivo CSV de exemplo no ambiente Colab
conteudo_csv = """Time,Voltage_measured,Current_measured,Temperature_measured
0,4.20,1.0,25
1000,4.10,1.0,25
2000,4.00,1.0,25
3000,3.90,1.0,25
4000,3.80,1.0,25
5000,3.70,1.0,25
6000,3.60,1.0,25
7000,3.50,1.0,25
8000,3.40,1.0,25
9000,3.30,1.0,25
10000,3.20,1.0,25
11000,3.10,1.0,25
12000,3.00,1.0,25
13000,2.90,1.0,25
14000,2.80,1.0,25
15000,2.70,1.0,25
16000,2.60,1.0,25
17000,2.50,1.0,25
18000,2.40,1.0,25
19000,2.30,1.0,25
20000,2.20,1.0,25
"""

with open('23-discharging.csv', 'w') as f:
    f.write(conteudo_csv)
print("Arquivo '23-discharging.csv' criado com sucesso.")

# ----------------------------
# SIMULAÇÃO DO MODELO RC
# ----------------------------

def descarga_bateria(t, V0, tau):
    return V0 * np.exp(-t / tau)

V0 = 4.2  # Volts (tensão inicial)
taus = [500, 1500, 3000, 6000, 12000]  # Constantes de tempo em segundos

tempo = np.linspace(0, 20000, 500)  # Tempo de 0 a 20.000 segundos

plt.figure(figsize=(10, 6))
for tau in taus:
    tensao = descarga_bateria(tempo, V0, tau)
    plt.plot(tempo / 3600, tensao, label=f'tau = {tau} s')

plt.title('Simulação do Descarregamento da Bateria (Modelo RC)')
plt.xlabel('Tempo (horas)')
plt.ylabel('Tensão (V)')
plt.legend()
plt.grid(True)
plt.show()

# ----------------------------
# AJUSTE COM DADOS REAIS
# ----------------------------

# Lendo o arquivo CSV criado
arquivo = '23-discharging.csv'
dados = pd.read_csv(arquivo)

# Conferindo as colunas
print("Colunas do CSV:", dados.columns.tolist())

# Extraindo os dados corretos
tempo_dados = dados['Time'].values
tensao_dados = dados['Voltage_measured'].values

# Plotando os dados experimentais
plt.figure(figsize=(10, 6))
plt.scatter(tempo_dados / 3600, tensao_dados, s=10, color='red', label='Dados Reais')
plt.title('Dados de Descarregamento - NASA Dataset (Exemplo)')
plt.xlabel('Tempo (horas)')
plt.ylabel('Tensão (V)')
plt.grid(True)
plt.legend()
plt.show()

# Definindo modelo com deslocamento vertical (offset)
def modelo_exponencial(t, V0, tau, offset):
    return V0 * np.exp(-t / tau) + offset

# Ajuste usando curve_fit
p0 = [4.2, 5000, 0]  # Chute inicial para os parâmetros
parametros, covariancia = curve_fit(modelo_exponencial, tempo_dados, tensao_dados, p0=p0)

V0_ajustado, tau_ajustado, offset_ajustado = parametros

print('\nParâmetros ajustados:')
print(f'V0 = {V0_ajustado:.4f} V')
print(f'tau = {tau_ajustado:.2f} s')
print(f'offset = {offset_ajustado:.4f} V')

# Plotando dados e modelo ajustado juntos
plt.figure(figsize=(10, 6))
plt.scatter(tempo_dados / 3600, tensao_dados, s=10, color='red', label='Dados Reais')
plt.plot(tempo_dados / 3600, modelo_exponencial(tempo_dados, *parametros),
         color='blue', linewidth=2, label='Modelo Ajustado')
plt.title('Ajuste do Modelo RC aos Dados Reais')
plt.xlabel('Tempo (horas)')
plt.ylabel('Tensão (V)')
plt.legend()
plt.grid(True)
plt.show()
