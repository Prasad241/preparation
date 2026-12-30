import numpy as np
import pandas as pd

# print(np.__version__)
# print(pd.__version__)


# marks=np.array([[78, 83, 58, 90], [37, 48, 19, 10], [11, 89, 24, 80], [46, 65, 83, 92]])
# print(marks)


# data = {
#     'Python':[78, 83, 58, 90],
#     'DSA':[37, 48, 19, 10],
#     'ADBMS':[11, 89, 24, 80],
#     'NT':[46, 65, 83, 92]
# }

# df=pd.DataFrame(data)
# print(df)

# marks=pd.Series([78, 45, 90, 14], index=["Mahi","Neha", "Rohit", "Swara"])
# print(marks)


# Accessing series elements

# print(marks["Mahi"])
# print(marks["Swara"])


# Series Operations

# print(marks.mean())
# print(marks.max())
# print(marks.min())
# print(marks.sum())

# data = {
#     "Name":["Mahi", "Neha", "Rohit", "Swara"],
#     "Python":[78, 83, 58, 90],
#     "DSA":[37, 48, 19, 10],
#     "ADBMS":[11, 89, 24, 80],
#     "NT":[46, 65, 83, 92],
# }

# df=pd.DataFrame(data)
# print(df)


# # Understand DataFrame properties
# print(df.shape) # tells how many rows and columns
# print(df.columns)

# print(df.index)
# print(df.size)
# print(df.dtypes)




df=pd.read_csv("sales.csv")
# print(df)


# print(df.head()) # display first five records
# print(df.tail()) #display last five records


# print(df.shape)  # check number of rows and colns

# print(df.info()) # coln datatypes and not null values

# print(df.describe()) # statistical summary of dataset

# print(df["Category"].unique()) # Unique category


print(df["Category"].value_counts()) # count the occurrence of each unique category

