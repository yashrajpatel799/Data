import matplotlib.pyplot as plt
# graph 
# n=int(20)
# x=list(map(lambda i:i,range(-n,n+1)))
# # negativesq=lambda x :(-1)*x*x
# # y=list(map(negativesq,x))
# sq=lambda x:x**2
# y=list(map(sq,x))

# plt.xlabel("x-axis")
# plt.ylabel("y-axis")
# plt.title("simple Line plot")

# plt.plot(x,y,'*')
# plt.show()


# # /for piechat
# labels=['python','java','c++','javascript']
# sizes=[40,25,20,15]
# plt.pie(sizes, labels=labels,autopct='%1.1f%%',startangle=140)
# plt.title('jai shree ram')
# plt.axis('equal')
# plt.show()
import seaborn as sns
import matplotlib.pyplot as plt
data = sns.load_dataset("tips")  # Dataset of restaurant bills and tips
# sns.histplot(data["total_bill"], kde=True)
# plt.title("Distribution of Total Bill")
# plt.show()
# sns.scatterplot(x="total_bill", y="tip", data=data, hue="sex")
# plt.title("Tip vs Total Bill by Gender")
# # plt.show()
# sns.boxplot(x="day", y="total_bill", data=data)
# plt.title("Total Bill by Day")
# plt.show()