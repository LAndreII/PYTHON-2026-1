import pandas as pd 



df = pd.read_csv("iris.csv", sep= ";")

df.to_csv("dfCopia.csv", sep=",", index=False)
# leer el archivo guardado
dfCopia = pd.read_csv("dfCopia.csv", sep=",")
print(dfCopia.head())
print(df)