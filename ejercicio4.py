import pandas as pd 



df = pd.read_csv("iris.csv", sep= ";")

df.to_csv("dfCopia.csv", sep=",", index=False)

dfCopia = pd.read_csv("dfCopia.csv", sep=",")
print(dfCopia.head())
print(df)