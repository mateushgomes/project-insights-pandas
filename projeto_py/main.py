import pandas as pd
# CONFIGURAÇÃO DE MOEDA (Padrão Brasileiro para o Pandas)
pd.options.display.float_format = 'R$ {:,.2f}'.format

# 1. Dados de entrada (Interação com o usuário)
analista = input("Nome do Analista Responsável: ")
arquivo = input("Nome do arquivo CSV para análise (ex: projetos.csv): ")

# 2. Validação e segurança, exibindo a mensagem de saída
if arquivo.endswith(".csv"):
    
    print(f"\nIniciando o Project Insights...")
    print(f"Analista Responsável: {analista}")

    # Caminho do arquivo (pode ser ajustado conforme a estrutura de pastas)
    caminho_arquivo = f"dados/{arquivo}"
    print(f"Carregando dados de: {caminho_arquivo}...\n")

    # O pd.read vai na pasta 'dados' e tenta ler o arquivo especificado pelo usuário e joga na variavel 'df'
    df = pd.read_csv(caminho_arquivo)

    # Exibe o resultado do DataFrame para o usuário
    print(df)

    #Título do relatório
    print("======Análise de Projetos - Relatório Completo======")

    #Total de orçamentos
    print(f"O orçamento total é: R$ {df['orcamento'].sum():,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.'))

    #Saldo financeiro (Orçamento - Gasto Atual)
    df['saldo_financeiro'] = df['orcamento'] - df['gasto_atual']
    print(f"O saldo total do projeto é: R$ {df['saldo_financeiro'].sum():,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.'))
   
   # Orcamento por departamento
    print("\nOrçamento por Departamento:")
    print(df.groupby('departamento')['orcamento'].sum())
   
    #Status dos projetos
    print("\nStatus dos Projetos:")
    print(df['status'].value_counts())

    print(f"\n[SUCESSO] Dados carregados com Pandas!")
else:
    print(f"\n[ERRO] O arquivo '{arquivo}' não é um formato válido.")
    print("Por favor, execute novamente e digite um arquivo que termine com .csv")

