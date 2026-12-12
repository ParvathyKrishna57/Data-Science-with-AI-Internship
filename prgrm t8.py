import pandas as pd
import matplotlib.pyplot as plt

myclass=[]
myclass.append({"name":"anu","rollno":1,"total_mark":150})
myclass.append({"name":"arya","rollno":2,"total_mark":130})
myclass.append({"name":"riya","rollno":3,"total_mark":110})
myclass.append({"name":"alan","rollno":4,"total_mark":140})
myclass.append({"name":"arjun","rollno":5,"total_mark":122})
myclass.append({"name":"kripa","rollno":6,"total_mark":138})
myclass.append({"name":"kavya","rollno":7,"total_mark":115})
myclass.append({"name":"tom","rollno":8,"total_mark":150})
myclass.append({"name":"jerry","rollno":9,"total_mark":120})
myclass.append({"name":"jake","rollno":10,"total_mark":100})
df = pd.DataFrame(myclass)
print(df)
plt.plot(df["rollno"],df["total_mark"],marker='o')
plt.xlabel("RollNo")
plt.ylabel("Mark")
plt.show()
