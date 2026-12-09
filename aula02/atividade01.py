import pandas as pd

df_vendas = pd.read_excel('./aula02/vendas_roupas.xlsx')
print(df_vendas.head(10))

print('\n\nTotal de Unidades Vendidas')
print(f'Unidades: {df_vendas["Unidades Vendidas"].sum()}')

print('\n\nMédia de Preços dos Produtos')
print(f'Valor: R$ {round(df_vendas["Preco por Unidade (R$)"].mean(), 2)}')

print('\n\nMaior Valor de Faturamento')
print(f'Valor: R$ {df_vendas["Faturamento Total (R$)"].max()}')

print('\n\nMenor Valor de Faturamento')
print(f'Valor: R$ {df_vendas["Faturamento Total (R$)"].min()}')

print('\n\nProdutos com Nível de Satisfação Baixo')
print(df_vendas[df_vendas['Satisfacao'] == 'BAIXO'])

print('\n\nProdutos com Faturamento Acima da Média')
media = df_vendas['Faturamento Total (R$)'].mean()
print(df_vendas[df_vendas['Faturamento Total (R$)'] > media])