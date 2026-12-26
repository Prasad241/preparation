import numpy as np
import matplotlib.pyplot as plt

#Student Names
students=np.array(["Charu","Bharat","swara","Ashish","Rohan"])


# marks

marks=np.array([
    [78,85,94,82],
    [89,35,96,79],
    [63,65,28,69],
    [56,38,71,63],
    [86,69,76,89],
])


subjects=["Python","DSA","ADBMS","NT"]
print(marks)
print(subjects)



#calculate subject wise average
sub_avg=marks.mean(axis=0)


#calculate student wise average
std_avg=marks.mean(axis=1)

print("Subject wise average:",sub_avg)
print("Student wise average:",std_avg)



#1. Line graph - Subject wise average
plt.plot(
subjects,
sub_avg,
color="blue",
marker="*",
linestyle="-",
linewidth=2,
markersize=8
)

plt.title("Subject wise average")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(True)
plt.show()


#Bar chart - Student wise average
plt.bar(
    students,
    std_avg,
    color=["blue","green","orange","purple"]
)
plt.title("Student wise average")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y")
plt.show()



#Multiple line graph 
plt.plot((subjects),marks[0],marker="o",label="Charu")
plt.plot((subjects),marks[1],marker="s",label="Bharat")
plt.plot((subjects),marks[2],marker="^",label="Swara")
plt.plot((subjects),marks[3],marker="d",label="Ashish")
plt.plot((subjects),marks[0],marker="*",label="Rohan")

plt.title("Subject wise student performance")
plt.xlabel("Subjects")
plt.ylabel("Marks")



plt.legend()
plt.grid(True)
plt.ylim(0, 100)
plt.show()