import pandas as pd

data=[]

for i in range(3):
    dt=pd.read_csv(r"data/daily_sales_data_"+str(i)+".csv")
    dt["product"]=dt["product"].str.strip().str.lower()
    dt=dt[dt["product"] == "pink morsel"]
    
    dt["price"]=(dt["price"].str.replace("$","",regex=False).astype(float))
    dt["sales"]=dt["quantity"]*dt["price"]

    dt=dt[["sales","date","region"]]

    data.append(dt)

data=pd.concat(data,ignore_index=True)

data.to_csv("outputs.csv",index=False)