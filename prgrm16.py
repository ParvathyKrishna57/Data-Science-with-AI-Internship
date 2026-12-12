# import yfinance as yf

# #Download stock data
# data=yf.download("AAPL",start="2015-01-01",end="2025-01-01")

#save dataset

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
#Load dataset
data=pd.read_csv("stock_data.csv", index_col="Date", parse_dates=True)
print(data.head())
data["MA"]= data["Close"].rolling(window=50).mean()
#Plot the data
plt.figure(figsize=(12,6))
plt.plot(data.index, data["Close"], label="Close Price")
plt.plot(data.index, data["MA"], label="Moving average")
plt.xlabel("Date")
plt.ylabel("Price")
plt.title("Stock proce prediction")
plt.legend()
plt.show()

data=data.dropna()
X=data.index.values.reshape(-1,1)
y=data["Close"].values
model=LinearRegression()
model.fit(X,y)
#prediction
future_price=model.predict([[data.index[-1].timestamp()]])
future_price=model.predict([[data.index[-1].timestamp()]])
print("price",future_price)