import pandas as pd

df=pd.read_csv("sales.csv") #reading csv file

print(df)
print(df.head()) #display first five records
print(df.tail()) #display last five records
print(df.shape) #returns number of rows and columns

print(df.info()) #returns columns datatypes and not-null values, basically information

print(df.describe()) #statistical summary of the dataset

print(df["Category"].unique())  #unique category

print(df["Category"].value_counts()) #count the occurence of each unique category


#Filtering and Sorting

exp_product=df[df["Price"]>100]
print(exp_product)


result=df[
    (df["Category"]=="Electronics") &
    (df["Price"]>100)
]
print(result)