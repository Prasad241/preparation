import pandas as pd

df=pd.read_csv("sales.csv") #reading csv file

# print(df)
# print(df.head()) #display first five records
# print(df.tail()) #display last five records
# print(df.shape) #returns number of rows and columns

# print(df.info()) #returns columns datatypes and not-null values, basically information

# print(df.describe()) #statistical summary of the dataset

# print(df["Category"].unique())  #unique category

# print(df["Category"].value_counts()) #count the occurence of each unique category


#Filtering and Sorting

exp_product=df[df["Price"]>100]
print(exp_product)


result=df[
    (df["Category"]=="Electronics") &
    (df["Price"]>100)
]
print(result)


#sorted in the descending order of price

sorted_df=df.sort_values(
    by="Price",
    ascending=False
)
print(sorted_df)

#Sort based on Multiple column

sort_df=df.sort_values(
    by=["Category","Price"],
    ascending=[True,False]
)
print(sort_df)


## Handling missing values and duplicate data

data={
    "Name":["Rohan", "Harshita", "Chitra", "Rohan", "Ameya", "Chitra"],
    "Marks":[85, 75, 74, 85, 91, 74],
    "Attendance":[72, 56, None, 85, None]

}
df=pd.DataFrame(data)
print(df)


#Identifying missing values

print(df.isnull())

#Remove records containing missing values
clean_df=df.dropna()
print(clean_df)


#Fill mising values
df=["Marks"]=df["Marks"].fillna(df["Marks"].mean())
df=["Attendance"]=df["Attendance"].fillna(df["Marks"].mean())
print(df)


#Identifying Duplicate Records

print(df.duplicated())
df=df.drop_duplicates()
print(df)



#Create category based on price
df["Price_category"]=df["Price"].apply(
    lambda x:"Premium" if x>100
    else "Medium" if x>=30
    else "Budget"
)
print (df[["Product","Price","Price_Category"]])


#Calculate discount and discounted price
#10% discount on all products

df["Discount"]=df["Price"]*0.10
df["Disc_Price"]=df["Price"]-df["Discount"]
print(df[[
    "Product",
    "Price",
    "Discount",
    "Disc_Price"
]])


#Apply category specific discount
#Electronic 10%
#Furniture 15%
#Office Supplies 15%
#Stationary 8%

disc_rates={
    "Electronics":0.10,
    "Furniture":0.15,
    "Office Supplies":0.15,
    "Stationary":0.08
}
df["Discount_rate"]=df["Category"].map(disc_rates)
df["Final_Price"]=(df["Price"]*(1-df["Discount_Rate"]))


print(df[[
    "Product",
    "Category",
    "Price",
    "Discount_Rate"
    "Final_Price"
]])



#Grouping and aggregation

#Calculate the revenue category wise

category_sales=df.groupby("Category")["Revenue"].sum()
print(category_sales)
