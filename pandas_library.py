# import pandas as pd

# df=pd.read_csv("sales.csv")
# print(df)

# # #Displaying first five records
# # print(df.head())

# # #Displaying last five records
# # print(df.tail())

# # #Check the no of rows and columns
# # print(df.shape)

# # #Understand the column datatype and not null values
# # print(df.info())

# # #Statistical summary of the dataset
# # print(df.describe())

# # #Unique category (shows all categories in the column)
# # print(df["Category"].unique())

# # # count the Occurrence of each unique category
# # print(df["Category"].value_counts())

# # #Filtering and Sorting Data
# # expensive_price = df[df["Price"]>100]
# # print(expensive_price)

# # #Filtering the data based of multiple conditions

# # result = df[
# #     (df["Category"]=="Electronics") &
# #     (df["Price"] < 50)]
# # print(result)

# # #Sort the products by price
# # sorted_df = df.sort_values(
# #     by="Price",
# #     ascending = False
# # )

# # print(sorted_df)

# # #Sort based on multiple column
# # sort_df = df.sort_values(
# #     by = ["Category","Price"],
# #     ascending=[True,False]
# # )
# # print(sort_df)

# # #Data Transformation
# # #Handling missing and duplicates values


# # # data = {
# # #     "Name" : ["Rohan","Harshita","Chitra", "Rohan", "Ameya", "Chitra" ],
# # #     "Marks" : [85,75,None,85,None,74],
# # #     "Attendance" : [72,56,None,85,72,None]
# # # }
# # #
# # # df = pd.DataFrame(data)
# # #
# # # #Identify Missing values
# # # print(df.isnull())
# # #
# # # #Count the missing values column wise
# # #
# # # print(df.isnull().sum())
# # #
# # # #Remove records containing missing values
# # # clean_df = df.dropna()
# # # print(clean_df)
# # #
# # # #Fill the missing values
# # # df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
# # # print(df)
# # #
# # # df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())
# # # print(df)
# # #
# # # #find duplicate records
# # # print(df.duplicated())
# # #
# # # #remove duplicate records
# # # df = df.drop_duplicates(subset="Name")
# # # print(df)

# # df=pd.read_csv("sales.csv")

# # df["Price_Category"] = df["Price"].apply(
# #     lambda x : "Premium" if x>100
# #     else "Medium" if x>=30
# #     else "Budge"
# # )

# # print(df[["Product","Price","Price_Category"]])




# # df["Discount"] = df["Price"]*0.10
# # df["Disc_Price"] = df["Price"] - df["Discount"]
# # print(df[["Product","Price","Discount","Disc_Price"]])


# # disc_rates = {
# #     "Electronics" : 0.10,
# #     "Furniture" : 0.15,
# #     "Office Supplies" : 0.15,
# #     "Stationary" : 0.08
# # }

# # df["Discount_Rate"] = df["Category"].map(disc_rates)
# # df["Final_Price"] = (df["Price"]) * (1-df["Discount_Rate"])

# # print(df[["Product","Category","Price","Discount_Rate","Final_Price"]])


# # #Grouping and aggregation

# # #Calculate the revenue category wise

# # category_sales=df.groupby("Category")["Revenue"].sum()
# # print(category_sales)


# # #Calculate multiple aggregate values
# # category_report=df.groupby("Category").agg(
# #     Total_ord=("OrderId","Count"),
# #     Total_qty=("Quantity","Sum"),
# #     Total_rev=("Revenue","Sum")
# #     Avg_order_revenue=("Revenue,","mean"),
# #     Avg_unit_price=("Price,","mean"),

# # )
# # print(category_report.rount(2))



# # #Overall sales summary
# # print("Total Revenue: ",df["Revenue"].sum())
# # print("Total Quantity sold ",df["Quantity"].sum())
# # print("Average Revenue per order ",df["Revenue"].mean())
# # print("Highest order revenue ",df["Revenue"].max())
# # print("Lowest order revenue ",df["Revenue"].min())
# # print("Total orders: ",df["OrderId"].count())



# ##Combining datasets - concat and merge

# #Concatenating dataframes
# group1=pd.DataFrame({
#     "Name":["Swara","Bharat"],
#     "Marks":[85,78]
# })

# group2=pd.DataFrame({
#     "Name":["Charu","Dev"],
#     "Marks":[65,95]
# })

# combined=pd.concat(
#     [group1,group2],
#     ignore_index=True
# )
# print(combined)


# #MErging two dataframes
# students=pd.DataFrame({
#     "Rno":[101,102,103],
#     "Name":["Ashish", "Charu", "Dev"]
# })

# marks=pd.DataFrame({
#     "Rno":[101, 102, 103],
#     "Python":[78, 65, 85],
#     "DSA":[87, 84, 96],
#     "ADBMS":[85, 86, 86, 86],
#     "NT": [74, 65, 68, 70] 
# })

# result=pd.merge(
#     students,
#     marks,
#     on="Rno"
# )
# print(result)




# 

import pandas as pd

df=pd.read_csv("sales.csv")


group1=pd.DataFrame({
    "Name":["Swara","Bharat"],
    "Marks":[85,78]
})

group2=pd.DataFrame({
    "Name":["Charu","Dev"],
    "Marks":[85,78]
})

combined=pd.concat(
    [group1,group2],ignore_index=True
)

print(combined)


# Student dataframes
student=pd.DataFrame({
    "Rno":[101,102,103],
    "Name":["Ashish","Charu","Dev"]
})

marks=pd.DataFrame({
    "Rno": [101,102,103],
    "Marks":[78,65,85],
    "DSA":[87,84,96],
    "ADBMS": [85,86,86],
    "NT": [74,65,68]
})

result = pd.merge(
    student,marks,
    on="Rno"
    )

print(result)





##Date and Time data

#Create a date column

sensor_data=pd.DataFrame({
    "Date":[
        "2026-12-01 09:00",
        "2026-12-01 10:00",
        "2026-12-01 11:00",
        "2026-12-02 09:00",
        "2026-12-02 10:00",
],
    "Temperature":[25, 30, 31, 29, 31],
    "Humidity:":[65, 60, 58, 63, 61]
})
sensor_data["Date"]=sensor_data["Date"].dt.day
sensor_data["Hour"]=sensor_data["Date"].dt.hour
sensor_data["Month"]=sensor_data["Date"].dt.month
sensor_data["Year"]=sensor_data["Date"].dt.year

print(sensor_data)


#Extract date components
# sensor_data["Day"]=sensor_data["Date"].dt.daysensor


#Daily Average Temperature
sensor_data["Dateonly"]=sensor_data["Date"].dt.date
daily_avg=sensor_data.groupby(
    "Dateonly"
)["Temperature"].mean()
print(daily_avg)