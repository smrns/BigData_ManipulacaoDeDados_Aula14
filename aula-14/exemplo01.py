import pandas as pd 
import polars as pl 
from datetime import datetime
import os

ENDERECO_DADOS = r'../Dados/'

try:
    print(f'Obtendo os dados..')
    inicio = datetime.now()

    #lista para guardar cada arquivo que termina com csv
    lista_arquivo = []

    # inicializando o df do bolsa familia
    df_bolsa_familia = None

    # listar os nomes dos arquivos da pasta dados
    lista_dir_arquivos = os.listdir(ENDERECO_DADOS)

    for arquivo in lista_dir_arquivos:
        if arquivo.endswith('.csv'):
            lista_arquivo.append(arquivo)

    # leitura dos arquivos
    for arquivo in lista_arquivo:
        df = pl.read_csv(ENDERECO_DADOS + arquivo, separator=';', encoding='iso-8859-1')
        print(df.head())

        # concatenar (juntar os dataframes)
        if df_bolsa_familia is None:
            df_bolsa_familia = df
        else:
            df_bolsa_familia = pl.concat([df_bolsa_familia, df])

        del df

        print(f'\nArquivo {arquivo} processado com sucesso!!')
        print(df_bolsa_familia.shape)



    df_bolsa_familia = df_bolsa_familia.with_columns(
        pl.col('VALOR PARCELA').str.replace(',', '.').cast(pl.Float64)
    )

    # Salvando em arquivo Parquet
    print(f'\nIniciando a gravação do arquivo Parquet..')
    df_bolsa_familia.write_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet')

    print(f'\n Arquivo salvo com sucesso!!!')


    final = datetime.now()
    print(f'\nTotal de tempo gasto {final - inicio}')

except Exception as e:
    print(f'Erro ao obter os dados.. {e}')