# Saneamento de Dados Jurídico-Financeiros com Python

Este projeto foi desenvolvido para automatizar o processo de limpeza (ETL) e padronização de carteiras de ativos jurídicos. O objetivo principal é transformar dados brutos e inconsistentes em relatórios estruturados para análise de risco e investimento.

## 📋 Contexto do Desafio

No setor financeiro, bases de dados de processos judiciais costumam apresentar alta inconsistência devido a múltiplas fontes de origem (Excel, LibreOffice, sistemas legados). Este script resolve os principais gargalos de integridade de dados encontrados nesse cenário.

## 🛠️ Funcionalidades Técnicas

### 1. Tratamento de Datas Híbridas
O script identifica e converte automaticamente dois tipos de entradas na mesma coluna:
- **Datas em Texto:** Formatos como `DD/MM/YYYY` ou `YYYY-MM-DD`.
- **Seriais de Planilha:** Conversão de números seriais (ex: `45231`) para objetos `datetime` reais, garantindo compatibilidade entre Excel e LibreOffice.

### 2. Higienização Financeira
- Remoção de caracteres não numéricos (R$, prefixos).
- **Inteligência de Separador:** Diferenciação entre o padrão brasileiro (vírgula decimal) e americano (ponto decimal) para evitar distorções de escala nos valores.

### 3. Padronização de Tribunais
- Uso de lógica de busca por palavras-chave (`fuzzy search` simplificado) para consolidar variações como `TJ-SP`, `SÃO PAULO` e `tjsp` na sigla padronizada `TJSP`.

### 4. Lógica de Auditoria (Data Quality)
- Diferente de limpezas genéricas, o script preserva códigos de erro (ex: `INV-888`) e sinaliza valores `Não Informados`. Isso permite que a equipe jurídica identifique registros que precisam de saneamento na origem sem perder a rastreabilidade do ativo.

## 🚀 Como Executar

1. **Pré-requisitos:**
   - Python 3.12+
   - Pandas

2. **Instalação:**
   ```bash
   pip install pandas