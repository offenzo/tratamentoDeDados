import pandas as pd

df = pd.read_excel('dados.ods', engine='odf')

def limparValidar(valor):
    texto = str(valor)
    numeros = ''.join(filter(str.isdigit, texto))
    if len(numeros) >= 7:
        return numeros
    return texto

df["idProcessos"] = df["processo"].apply(limparValidar)

def tratarDatas(valor):
    try:
        numSerial = pd.to_numeric(valor)
        return pd.to_datetime(numSerial, unit='D', origin='1899-12-30')
    except:
        return pd.to_datetime(valor, errors='coerce', dayfirst=True)

df["dataDistribuicao"] = df["data_distribuicao"].apply(tratarDatas) 

def tratarValores(valor):
    if pd.isna(valor) or str(valor).strip() == '':
        return 0.0
    
    texto = str(valor).upper().replace('R$', '').strip()
    
    if ',' in texto:
        texto = texto.replace('.', '')
        texto = texto.replace(',', '.')
    
    try:
        numeros = ''.join(filter(lambda x: x.isdigit() or x == '.', texto))
        return float(numeros)
    except:
        return "Não Informado"
    
df["valorEstimado"] = df["valor_estimado"].apply(tratarValores)

def tratarTribunais(valor):
    texto = str(valor).lower().strip()
    if 'tjsp' in texto or 'tribunal de justiça de são paulo' in texto or '-' in texto:
        return 'TJSP'
    elif 'tjrj' in texto or 'tribunal de justiça do rio de janeiro' in texto:
        return 'TJRJ'
    else:
        return 'OUTRO'
        
df["tribunalOrigem"] = df["tribunal_origem"].apply(tratarTribunais)

df.to_excel('dadosTratados.ods', index=False, engine='odf')
print("Arquivo 'dadosTratados.ods' gerado com sucesso!")

print(df[["idProcessos", "dataDistribuicao", "valorEstimado", "tribunalOrigem"]])