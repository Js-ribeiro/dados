import pandas as pd  

dados = pd.read_csv("Energy Production Dataset.csv", sep=",")

#limpeza dos dados

#renomeanto colunas e valores 

dados = dados.rename(columns={ "Production": "producao", 
                              "Source": "Fonte", 
                              "Date": "Data",
                              "Season": "Temporal" })

dados['Fonte'] = dados['Fonte'].replace({'Solar': 'Geracao_Solar', 'Wind': 'Geracao_Eolica'})

# separando uma amostra de 70% 

dados= dados.sample(frac=0.2)

# separanto as colunas desjadas 

dados = dados [["Data" , "Fonte" , "Temporal", "producao"]]

print(dados)

# separando o tipo de fonte e  pegando o maximo e o minimo 

dados_eolica = dados.query('Fonte=="Geracao_Eolica"').sort_values('producao')
dados_Solar = dados.query('Fonte=="Geracao_Solar"').sort_values('producao')

maximo_solar =  dados_Solar["producao"].max()
minimo_solar = dados_Solar["producao"].min()

maximo_eolica =  dados_Solar["producao"].max()
minimo_eolica = dados_Solar["producao"].min()


#separando a passada pelo 70% 



#realizando o calculo de uqnatas vezes passou 
corte_solar = maximo_solar * 0.7
corte_eolica = maximo_eolica * 0.7

alta_solar = dados_Solar.query('producao > @corte_solar').sort_values('producao')
alta_eolica = dados_eolica.query('producao > @corte_eolica').sort_values('producao')


alta_solar = alta_solar['producao'].value_counts().sum()
alta_eolica = alta_eolica['producao'].value_counts().sum()

print(alta_solar)
print(alta_eolica)
