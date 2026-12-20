import pandas as pd

s = pd.Series([1, 3, 5, None, 6, 8], index=['a','b','c','d','e','f'])
#print(s)

daf = pd.DataFrame({'names': ['Alice', 'Bob', 'Charlie', 'David'],
                   'age': [25, 30, 35, 40], 'marks': [85, 90, 95, 80]})

#print(daf)

df = pd.read_csv('Python/sales.csv')
#print(df.head())
#print(df.tail())
#print(df.describe())
#print(df.info())

#print(type(df[["OrderID","Product"]]))

#df.dropna()
#df.fillna(0)

#df["Quantity"] = df["Quantity"].astype(int)
#df["Quantity"] = df["Quantity"].astype("Int64")
#print(df.info())
          

          
          
          