import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import pandas as pd
df=pd.read_csv("FuelConsumption.csv")
print(df.head())
print(df.columns)
print(df.isnull())
sns.scatterplot(df,x="ENGINESIZE",y="CYLINDERS",hue="FUELTYPE")
plt.show()
corr_matrix = df.select_dtypes(include=['number']).corr()
plt.figure(figsize=(10,10))
sns.heatmap(corr_matrix,annot=True)
plt.show()
sns.pairplot(df,hue="FUELTYPE")
plt.show()
sns.barplot(data=df,x="ENGINESIZE",y="CYLINDERS")
plt.show()
