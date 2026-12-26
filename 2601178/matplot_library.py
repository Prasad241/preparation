# import matplotlib.pyplot as plt 

# x = [1, 2, 3, 4, 5]
# y = [10, 20, 15, 30, 25]


# plt.plot(x, y)

# plt.xlabel("Days")
# plt.ylabel("Sales")
# plt.title("Sales Growth")

# plt.show()


import matplotlib.pyplot as plt


## 1.Line Plot

# x = [1, 2, 3, 4, 5]
# y = [10, 20, 15, 30, 25]

# plt.plot(x, y)

# plt.xlabel("Days")
# plt.ylabel("Sales")
# plt.title("Sales Growth")

# plt.show()



## 2.Bar Chart

# names = ['A', 'B', 'C', 'D']
# marks = [80, 70, 90, 95]

# plt.bar(names, marks)

# plt.xlabel("Students")
# plt.ylabel("Marks")
# plt.title("Students Marks")

# plt.show()


## 3.Pie Chart

# subjects = ['Python', 'Java', 'C++']
# marks = [45, 35, 25]

# plt.pie(marks,labels=subjects, autopct='%1.2f%%')

# plt.title("Subject Distribution")

# plt.show()


## 4.Scatter Plot

# x = [1, 2, 3, 4, 5]
# y = [10, 15, 20, 25, 30]

# plt.scatter(x,y)

# plt.xlabel("Study Hours")
# plt.ylabel("Marks")
# plt.title("Study Hours vs Marks")

# plt.show()


## 5.Histogram


marks=[40, 50, 60, 60, 70, 70, 70, 80, 90, 90]

plt.hist(marks, bins=5)

plt.xlabel("Marks")
plt.ylabel("Frequency")

plt.title("Marks Distribution")

plt.show()