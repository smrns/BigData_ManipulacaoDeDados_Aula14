import pandas as pd 
import polars as pl 
from datetime import datetime
# pip install fastparquet # Para ler o arquivo parquet com o pandas, com o polars não precisa desta biblioteca instalada



ENDERECO_DADOS = r'../Dados/'

try:
    print(f'Lendo arquivo Parquet')
    inicio = datetime.now()

    #df_bolsa_familia = pd.read_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet')
    df_bolsa_familia = pl.read_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet')
    #print(df_bolsa_familia.head())

    df_filtrando = df_bolsa_familia.filter(pl.col('VALOR PARCELA') > 2500)
    print(df_filtrando.shape)

    # Ordenando e mostrando os 20 primeiro em ordem decrescente
    #print(df_bolsa_familia.sort('VALOR PARCELA', descending=True).head(20))



    final = datetime.now()
    print(f'\nTotal de tempo gasto {final - inicio}')

except Exception as e:
    print(f'Erro ao ler o arquivo Parquet. {e}')