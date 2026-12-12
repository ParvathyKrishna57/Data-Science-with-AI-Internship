import pandas as  pd
d={"Name":["manu","Raju","sam","vinu","anu","akshara","akhil","Ellijen"],
   "Age":[20,21,22,23,24,25,21,21]}
data=pd.DataFrame(d)
print(data.info())
print(data)
print(data.head())
print(data.head(4))
print(data.tail())
print(data.tail(4))
print(data["Name"])
