import pandas as pd 
import numpy as np
import polars as pl 
import matplotlib.pyplot as plt
from datetime import datetime
# pip install fastparquet # Para ler o arquivo parquet com o pandas, com o polars não precisa desta biblioteca instalada



ENDERECO_DADOS = r'../Dados/'

try:
    print(f'Lendo arquivo Parquet')
    inicio = datetime.now()

    # Leitura preguiçosa
    df_plano_execucao = pl.scan_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet')

    df_bolsa_familia = df_plano_execucao.collect()
    print(df_bolsa_familia.head())

    #df_filtrando = df_bolsa_familia.filter(pl.col('VALOR PARCELA') > 2500)
    #print(df_filtrando.shape)

    # Ordenando e mostrando os 20 primeiro em ordem decrescente
    #print(df_bolsa_familia.sort('VALOR PARCELA', descending=True).head(20))



except Exception as e:
    print(f'Erro ao ler o arquivo Parquet. {e}')


try:
    # array
    array_valor_parcela = np.array(df_bolsa_familia['VALOR PARCELA'])

except Exception as e:
    print(f'Erro ao obter o array. {e}')

try:

    plt.boxplot(array_valor_parcela, vert=False)
    plt.title('Distribuição bolsa família')

    final = datetime.now()
    print(f'\nTotal de tempo gasto {final - inicio}')

    plt.show()
    
except Exception as e:
    print(f'Erro ao ler o arquivo Parquet. {e}')