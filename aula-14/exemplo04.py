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
    df_plano_execucao = (pl.scan_parquet(
        ENDERECO_DADOS + 'bolsa_familia.parquet' #Dados

        # Delimitar as Séries 
        # ---- Tecnica para faciliar o agrupamento
        # Agrupamento
        # Soma
        # Ordenar



        )
    )

    df_bolsa_familia = df_plano_execucao.collect()
    print(df_bolsa_familia.head())



except Exception as e:
    print(f'Erro ao ler o arquivo Parquet. {e}')
