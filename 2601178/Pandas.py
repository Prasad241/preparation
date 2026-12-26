import pandas as pd

## 1.Series and Dataframes

#Series (one dimensional)

# s=pd.Series([10, 20, 30])
# print(s)


#Dataframe (two dimensional)

# data={
#     'Name':['Prasad','Sujal','Tanmay'],
#     'Age':[21, 22, 21],
#     'Marks':[88, 91, 95]
# }

# df=pd.Dataframe(data)
# print(df)
# print(pd.DataFrame(data))

## 2.Missing Data

# data={
#     'Name':['A', 'B', 'C'],
#     'Marks':[20, None, 33]
# }

# df=pd.DataFrame(data)
# print(df) 
# print(df.isnull()) 
# print(df.isnull().sum()) 
# # print(pd.DataFrame(data))

# # print(df.fillna(22))

# print(df.dropna())


## 3.Drop Entires

# data={
#     'Name':['A', 'B', 'C'],
#     'Marks':[88, 90, 70]
# }

# df = pd.DataFrame(data)

# #Drop a row
# df=pd.DataFrame(data)

# print(df.drop(1)) # drop row
# print(df.drop('Marks',axis=1)) #drop coln  axis=0 means row, axis=1 means coln



## 4.Selecting Entries (retriving specific rows or colns)

# data={
#      'Name':['A', 'B', 'C'],
#      'Marks':[88, 90, 70]
# }

# df=pd.DataFrame(data)
# print(df['Name']) # Select Single Coln
# print(df[['Name','Marks']]) # Select Single Coln
# print(df.loc(0))  # Using loc

# print(df.iloc(0))  # Select row by lable
# print(df.loc[0, 'Marks'])  # Select row integer position (selecting a perticular value)


## 5.Data Alignment

# s1= pd.Series([10, 20, 30], index=['a','b','c'])
# s2= pd.Series([10, 20, 30], index=['a','b','d'])

# print(s1+s2)



## 6.Rank and Sort

# Rank

# s= pd.Series([50, 20, 80, 40])
# print(s.rank())

# Sort

data={
    'Name':['A','B','C'],
    'Marks':[25, 11, 7]
}

df=pd.DataFrame(data)
# print(df.sort_values('Marks')) # Ascending
# print(df.sort_values('Marks', ascending=False)) #Descending
print(df.sort_index())


