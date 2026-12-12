import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression


data=pd.read_csv("Housing.csv")
print(data.head())
#replace yes and no 
data['mainroad']=data['mainroad'].replace({'yes':1,'no':0})
data['guestroom']=data['guestroom'].replace({'yes':1,'no':0})
data['basement']=data['basement'].replace({'yes':1,'no':0})
data['hotwaterheating']=data['hotwaterheating'].replace({'yes':1,'no':0})
data['airconditioning']=data['airconditioning'].replace({'yes':1,'no':0})
data['prefarea']=data['prefarea'].replace({'yes':1,'no':0})
data['furnishingstatus']=data['furnishingstatus'].replace({'furnished':1,'semi-furnished':0,'unfurnished':2})
print(data.head())
x=data.drop('price',axis=1).values
y=data['price'].values
print(y)
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2)
lr=LinearRegression()
lr.fit(x_train,y_train)
print(lr.predict(x_test))