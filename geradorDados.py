import pandas as pd

dados = {
    'processo': ['0001111-22.2023.8.26.0100', '2223334442023', '999.888-77/2022', 'INV-888'],
    'data_distribuicao': ['10/01/2023', '2023-05-15', '45231', 'DATA_INVALIDA'],
    'valor_estimado': ['R$ 1.200.500,00', '50000.00', 'Não Informado', 'R$ 10.000,50'],
    'tribunal_origem': [' tjsp ', 'tribunal de justiça do rio de janeiro', 'TJ-SP', 'TJRJ']
}

df = pd.DataFrame(dados)

df.to_excel('dados.ods', index=False, engine='odf')

print("Arquivo 'dados.ods' gerado com sucesso!")